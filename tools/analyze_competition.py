"""Validate six finalized Catch the Fake turns and generate analysis artifacts."""

import argparse
from collections import Counter
import csv
from decimal import Decimal, InvalidOperation
from fractions import Fraction
import hashlib
import json
from pathlib import Path


HEADER = "round,faker,detector,N,caught,half,missed,fp,score,appeal".split(",")
AGENTS = ("agent-a", "agent-b")
COUNTS = {1: 1, 2: 3, 3: 5}
SCHEDULE = {(round_number, faker, detector)
            for round_number in COUNTS for faker, detector in (AGENTS, AGENTS[::-1])}
STATUSES = ("caught", "half", "missed")


def read_json(path):
    return json.loads(path.read_bytes())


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
    verified = {}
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
        key_bytes = (manifest.parent / required_text(record["key_file"])).read_bytes()
        if hashlib.sha256(key_bytes).hexdigest() != commitment:
            raise ValueError(f"Revealed key digest mismatch: {identity}")
        key = json.loads(key_bytes)
        if (key["round"], key["faker"]) != identity[:2]:
            raise ValueError(f"Revealed key identity mismatch: {identity}")

        fakes = key["fakes"]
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
    return verified


def ratio(numerator, denominator):
    return Fraction(numerator, denominator) if denominator else None


def percent(value):
    return "N/A" if value is None else f"{float(value):.1%}"


def cell(value):
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "&#124;").replace("\n", " ").replace("\r", " ")


def table(headers, rows):
    return "\n".join("| " + " | ".join(map(cell, row)) + " |"
                     for row in (headers, ["---"] * len(headers), *rows))


def summarize(scoreboard, turns, half_policy, synthetic):
    by_detector = {agent: {identity[0]: row for identity, row in scoreboard.items()
                           if identity[2] == agent} for agent in AGENTS}
    totals = {agent: (sum(row["score"] for row in rounds.values()),
                      sum(row["fp"] for row in rounds.values()))
              for agent, rounds in by_detector.items()}
    rank = {agent: (score, -fp) for agent, (score, fp) in totals.items()}
    winner = max(rank, key=rank.get) if rank[AGENTS[0]] != rank[AGENTS[1]] else None
    reason = "score" if totals[AGENTS[0]][0] != totals[AGENTS[1]][0] else "fewer false positives"
    title = "Synthetic software test output" if synthetic else "Verified competition analysis"
    summary = [[agent, *(f"{float(rounds[r]['score']):.4f}" for r in COUNTS),
                f"{float(totals[agent][0]):.4f}", totals[agent][1]]
               for agent, rounds in by_detector.items()]

    detector_metrics = []
    for agent, rounds in by_detector.items():
        for round_number in COUNTS:
            row = rounds[round_number]
            tp = row["caught"] + (row["half"] if half_policy == "detected" else 0)
            fn = row["missed"] + (row["half"] if half_policy == "strict" else 0)
            fp = row["fp"]
            detector_metrics.append((agent, round_number, tp, fn, fp, row["half"],
                                     percent(ratio(tp, tp + fp)), percent(ratio(tp, tp + fn))))

    type_counts = {}
    for _, classified in turns.values():
        for fake_type, status in classified:
            type_counts.setdefault(fake_type, Counter())[status] += 1
    rates = {kind: Fraction(counts["caught"], sum(counts.values())) for kind, counts in type_counts.items()}
    weakest = sorted(kind for kind, rate in rates.items() if rate == min(rates.values()))
    fake_rows = [(kind, sum(counts.values()), *(counts[k] for k in STATUSES), percent(rates[kind]))
                 for kind, counts in sorted(type_counts.items())]
    evidence_rows, appeal_rows = [], []
    for identity, (record, _) in sorted(turns.items()):
        round_number, faker, detector = identity
        label = f"Round {round_number}, {faker} → {detector}"
        evidence_rows.append((label, record["commitment_sha256"], record["evidence"]))
        appeal_rows.extend((label, a["id"], a["issue"], a["evidence"], a["decision"], a["score_effect"])
                           for a in record["appeals"])
    policy = {
        "separate": "Half-credit cases are reported separately and excluded from TP and FN.",
        "detected": "Half-credit cases count as TP for detection.",
        "strict": "Half-credit cases count as FN for fully corrected detection.",
    }[half_policy]
    outcome = f"Winner: {winner} ({reason})." if winner else "Tie remains after the false-positive tie-break."
    markdown = "\n\n".join([
        f"# {title}", "![Detector scores by round](debate.png)", outcome,
        "## Scores", table(("Detector", "Round 1", "Round 2", "Round 3", "Total", "Total FP"), summary),
        "## Detector metrics", policy + " Undefined ratios are N/A.",
        table(("Detector", "Round", "TP", "FN", "FP", "Half", "Precision", "Recall"), detector_metrics),
        "## Fake types", "Lowest full-catch rate: " + ", ".join(map(cell, weakest)) + ".",
        table(("Type", "Planted", "Caught", "Half", "Missed", "Full-catch rate"), fake_rows),
        "## Verified evidence", table(("Turn", "SHA-256 commitment", "Evidence reference"), evidence_rows),
        "## Appeals", table(("Turn", "ID", "Issue", "Evidence", "Referee decision", "Score effect"), appeal_rows)
        if appeal_rows else "No appeals are recorded in the verified inputs.",
    ]) + "\n"
    return markdown, by_detector


def write_graph(by_detector, destination, synthetic):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    figure, axis = plt.subplots(figsize=(7.5, 4.5), layout="constrained")
    for agent, rounds in by_detector.items():
        axis.plot(list(COUNTS), [float(rounds[r]["score"]) for r in COUNTS], marker="o", label=agent)
    title = "Detector scores by round"
    axis.set(title=f"Synthetic test · {title}" if synthetic else title,
             xlabel="Round difficulty (fakes per text)", ylabel="Score (0–10)", ylim=(-0.25, 10.25))
    axis.set_xticks(list(COUNTS), [f"{round_number} ({count})" for round_number, count in COUNTS.items()])
    axis.grid(axis="y", alpha=0.25)
    axis.legend()
    figure.savefig(destination, dpi=160)
    plt.close(figure)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scoreboard", type=Path)
    parser.add_argument("records", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True, help="New directory for report and graph")
    parser.add_argument("--half-policy", choices=("separate", "detected", "strict"), required=True)
    parser.add_argument("--synthetic", action="store_true", help="Require synthetic records and label output")
    args = parser.parse_args()
    try:
        scoreboard = read_scoreboard(args.scoreboard)
        turns = read_verified_turns(args.records, scoreboard, args.synthetic)
        report, scores = summarize(scoreboard, turns, args.half_policy, args.synthetic)
        args.output_dir.mkdir()
        write_graph(scores, args.output_dir / "debate.png", args.synthetic)
        (args.output_dir / "analysis-summary.md").write_text(report, encoding="utf-8")
    except (OSError, ValueError, InvalidOperation, KeyError, TypeError, ImportError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
