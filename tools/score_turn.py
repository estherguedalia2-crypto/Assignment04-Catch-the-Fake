"""Score a Catch the Fake turn with the offline Lesson 09 cosine helper."""

import argparse
import json
import os
from pathlib import Path

def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON field")
    return result

def invalid_constant(value):
    raise ValueError(f"Invalid JSON constant: {value}")

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"),
                      object_pairs_hook=unique_object, parse_constant=invalid_constant)


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def validate(key, answers):
    rounds = {1: 1, 2: 3, 3: 5}
    if not isinstance(key, dict) or key.keys() != {"round", "faker", "topic", "fakes"}:
        raise ValueError("Key requires round, faker, topic, and fakes")
    round_number = key["round"]
    if (type(round_number) is not int or round_number not in rounds
            or key["faker"] not in ("agent-a", "agent-b") or not nonblank(key["topic"])):
        raise ValueError("Invalid round, faker, or topic")
    fakes = key["fakes"]
    if not isinstance(fakes, list) or len(fakes) != rounds[round_number]:
        raise ValueError("Wrong number of fakes for the round")
    ids = set()
    for fake in fakes:
        if (not isinstance(fake, dict) or fake.keys() != {"id", "type", "fake", "truth"}
                or type(fake["id"]) is not int or fake["id"] in ids
                or not all(nonblank(fake[field]) for field in ("type", "fake", "truth"))):
            raise ValueError("Each fake requires a unique integer id, type, fake, and truth")
        ids.add(fake["id"])
    if not isinstance(answers, list):
        raise ValueError("Answer must be a JSON list")
    claims = set()
    for answer in answers:
        if (not isinstance(answer, dict) or not {"claim"} <= answer.keys() <= {"claim", "correction"}
                or not nonblank(answer["claim"])
                or (answer.get("correction") is not None and not isinstance(answer["correction"], str))):
            raise ValueError("Answer requires a nonblank claim and optional text correction")
        claim = " ".join(answer["claim"].casefold().split())
        if claim in claims:
            raise ValueError("Duplicate claim")
        claims.add(claim)
    return fakes


def adjudications(records, count):
    allowed = {"faker": ("accept_correction",),
               "referee": ("accept_correction", "reject_correction", "false_positive", "exclude")}
    if not isinstance(records, list):
        raise ValueError("Adjudication must be a JSON list")
    decisions = {}
    for record in records:
        if not isinstance(record, dict) or record.keys() != {"answer", "actor", "decision", "reason"}:
            raise ValueError("Adjudication requires answer, actor, decision, and reason")
        number, actor = record["answer"], record["actor"]
        if (type(number) is not int or not 1 <= number <= count or number - 1 in decisions
                or actor not in ("faker", "referee") or record["decision"] not in allowed[actor]
                or not nonblank(record["reason"])):
            raise ValueError("Invalid or duplicate adjudication")
        decisions[number - 1] = record["decision"]
    return decisions


def score(fakes, answers, decisions, similarity):
    active = [index for index in range(len(answers)) if decisions.get(index) != "exclude"]
    candidates = []
    for answer_index in active:
        for fake_index, fake in enumerate(fakes):
            claim_score = similarity(answers[answer_index]["claim"], fake["fake"])
            if claim_score >= 0.75:
                candidates.append((-claim_score, answer_index, fake_index))
    matches, used = {}, set()
    for _, answer_index, fake_index in sorted(candidates):
        if answer_index not in used and fake_index not in matches:
            matches[fake_index] = answer_index
            used.add(answer_index)

    fp = sum(decisions.get(index) == "false_positive" for index in active)
    for index in active:
        decision = decisions.get(index)
        if index in used and decision == "false_positive":
            raise ValueError(f"Answer {index + 1} matched a fake and cannot be a false positive")
        if index not in used and decision != "false_positive":
            raise ValueError(f"Unmatched answer {index + 1} requires referee adjudication")

    results = []
    counts = dict(caught=0, half=0, missed=0)
    for fake_index, fake in enumerate(fakes):
        index = matches.get(fake_index)
        status = "missed"
        if index is not None:
            correction = answers[index].get("correction")
            decision = decisions.get(index)
            if decision == "accept_correction" and not nonblank(correction):
                raise ValueError(f"Answer {index + 1} has no correction to accept")
            correct = decision == "accept_correction" or (
                decision != "reject_correction" and nonblank(correction)
                and similarity(correction, fake["truth"]) >= 0.80)
            status = "caught" if correct else "half"
        counts[status] += 1
        results.append({"id": fake["id"], "status": status, "answer": None if index is None else index + 1})
    total = max(0, 10 * (counts["caught"] + 0.5 * counts["half"]) / len(fakes) - fp)
    return {"fakes": results, **counts, "fp": fp, "score": total}


def course_similarity(fakes, answers):
    os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    from judge_tools import cosine_similarity, embed_texts

    texts = dict.fromkeys(text for fake in fakes for text in (fake["fake"], fake["truth"]))
    texts.update(dict.fromkeys(text for answer in answers
                               for text in (answer["claim"], answer.get("correction")) if nonblank(text)))
    vectors, _, _ = embed_texts(tuple(texts))
    embeddings = dict(zip(texts, vectors))
    return lambda left, right: cosine_similarity(embeddings[left], embeddings[right])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key", type=Path)
    parser.add_argument("answer", type=Path)
    parser.add_argument("--adjudication", type=Path)
    args = parser.parse_args()
    try:
        answers = read_json(args.answer)
        fakes = validate(read_json(args.key), answers)
        decisions = adjudications(read_json(args.adjudication) if args.adjudication else [], len(answers))
        result = score(fakes, answers, decisions, course_similarity(fakes, answers) if answers else None)
    except (OSError, ImportError, ValueError, RuntimeError) as error:
        parser.error(str(error))
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()
