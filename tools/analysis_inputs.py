"""Validate the scoreboard and revealed evidence used by the analyzer."""

from collections import Counter
import csv
from decimal import Decimal
from fractions import Fraction
import hashlib
import json
from pathlib import Path

if __package__:
    from .score_turn import invalid_constant, read_json, unique_object, validate
else:
    from score_turn import invalid_constant, read_json, unique_object, validate


HEADER = "round,faker,detector,N,caught,half,missed,fp,score,appeal".split(",")
AGENTS = ("agent-a", "agent-b")
COUNTS = {1: 1, 2: 3, 3: 5}
SCHEDULE = {(round_number, faker, detector)
            for round_number in COUNTS for faker, detector in (AGENTS, AGENTS[::-1])}
STATUSES = ("caught", "half", "missed")


def read_scoreboard(path):
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != HEADER:
            raise ValueError("Scoreboard header differs from the required schema")
        rows = list(reader)
    if len(rows) != len(SCHEDULE):
        raise ValueError(f"Expected six finalized scoreboard rows, found {len(rows)}")
    result = {}
    for row in rows:
        if None in row or any(value is None for value in row.values()):
            raise ValueError("Malformed scoreboard row")
        identity = (int(row["round"]), row["faker"], row["detector"])
        if identity not in SCHEDULE or identity in result:
            raise ValueError(f"Unexpected or duplicate scoreboard turn: {identity}")
        for field in ("N", *STATUSES, "fp"):
            row[field] = int(row[field])
            if row[field] < 0:
                raise ValueError(f"Negative {field} for {identity}")
        if row["N"] != COUNTS[identity[0]] or sum(row[k] for k in STATUSES) != row["N"]:
            raise ValueError(f"Inconsistent fake counts for {identity}")
        exact = max(Fraction(0), Fraction(5 * (2 * row["caught"] + row["half"]), row["N"]) - row["fp"])
        reported = Decimal(row["score"])
        if not reported.is_finite() or abs(Fraction(reported) - exact) > Fraction(1, 10**12):
            raise ValueError(f"Score does not match course formula for {identity}")
        row["score"] = exact
        result[identity] = row
    return result


def required_text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Required record field must contain nonempty text")
    return value


def read_verified_turns(manifest, scoreboard, synthetic):
    document = read_json(manifest)
    expected_mode = "synthetic" if synthetic else "official"
    if document["mode"] != expected_mode:
        raise ValueError(f"Expected {expected_mode} records")
    records = document["turns"]
    if not isinstance(records, list) or len(records) != len(SCHEDULE):
        raise ValueError("Expected six verified turn records")
    verified, topics = {}, {}
    for record in records:
        round_number = record["round"]
        if type(round_number) is not int:
            raise ValueError("Record round must be an integer")
        identity = (round_number, record["faker"], record["detector"])
        if identity not in scoreboard or identity in verified:
            raise ValueError(f"Unexpected or duplicate verified turn: {identity}")
        if record["status"] != "verified":
            raise ValueError(f"Turn is not verified: {identity}")
        required_text(record["evidence"])
        commitment = required_text(record["commitment_sha256"]).lower()
        key_path = Path(required_text(record["key_file"]))
        directory = manifest.resolve().parent
        key_path = (directory / key_path).resolve()
        if not key_path.is_relative_to(directory):
            raise ValueError("Revealed key path must stay inside the manifest directory")
        key_bytes = key_path.read_bytes()
        if hashlib.sha256(key_bytes).hexdigest() != commitment:
            raise ValueError(f"Revealed key digest mismatch: {identity}")
        key = json.loads(key_bytes.decode("utf-8"), object_pairs_hook=unique_object,
                         parse_constant=invalid_constant)
        if type(key["round"]) is not int or (key["round"], key["faker"]) != identity[:2]:
            raise ValueError(f"Revealed key identity mismatch: {identity}")

        if expected_mode == "official" and key["topic"].upper().startswith("SYNTHETIC"):
            raise ValueError(f"Synthetic key in official analysis: {identity}")
        fakes = validate(key, [])
        topic = " ".join(key["topic"].casefold().split())
        if topic != topics.setdefault(round_number, topic):
            raise ValueError(f"Both turns must use the same topic in round {round_number}")
        results = record["results"]
        row = scoreboard[identity]
        if type(record["fp"]) is not int or record["fp"] != row["fp"]:
            raise ValueError(f"Verified false-positive count disagrees with scoreboard: {identity}")
        if not isinstance(fakes, list) or not isinstance(results, list) or len(fakes) != row["N"]:
            raise ValueError(f"Invalid fake records: {identity}")
        types = {fake["id"]: required_text(fake["type"]) for fake in fakes}
        classes = {result["id"]: result["status"] for result in results}
        if (len(types) != len(fakes) or len(classes) != len(results) or types.keys() != classes.keys()
                or any(type(fake_id) is not int for fake_id in (*types, *classes))):
            raise ValueError(f"Duplicate, missing, or invalid fake IDs: {identity}")
        counts = Counter(classes.values())
        if counts.keys() - set(STATUSES) or any(counts[k] != row[k] for k in STATUSES):
            raise ValueError(f"Per-fake results disagree with scoreboard: {identity}")

        appeals = record["appeals"]
        if not isinstance(appeals, list):
            raise ValueError("Appeals must be a list")
        refs = []
        for appeal in appeals:
            refs.append(required_text(appeal["id"]))
            for field in ("issue", "evidence", "decision", "score_effect"):
                required_text(appeal[field])
        if len(set(refs)) != len(refs) or ", ".join(refs) != row["appeal"].strip():
            raise ValueError(f"Appeal references disagree with scoreboard: {identity}")
        verified[identity] = (record, [(types[i], classes[i]) for i in types])
    if len(set(topics.values())) != len(COUNTS):
        raise ValueError("Each round must use a new topic")
    return verified
