"""Validate six finalized Catch the Fake turns and generate analysis artifacts."""

import argparse
from collections import Counter
from decimal import InvalidOperation
from fractions import Fraction
from pathlib import Path

if __package__:
    from .analysis_inputs import AGENTS, COUNTS, STATUSES, read_scoreboard, read_verified_turns
else:
    from analysis_inputs import AGENTS, COUNTS, STATUSES, read_scoreboard, read_verified_turns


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
    styles = (
        dict(color="#176a92", marker="o", markersize=9, markerfacecolor="white", linewidth=3),
        dict(color="#a04400", marker="D", markersize=4, linestyle="--", linewidth=1.5),
    )
    for (agent, rounds), style in zip(by_detector.items(), styles):
        axis.plot(list(COUNTS), [float(rounds[r]["score"]) for r in COUNTS], label=agent, **style)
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
