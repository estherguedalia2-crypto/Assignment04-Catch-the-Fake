# Debate and analysis

## Evidence and scores

TODO Link the six verified turn records and the final scoreboard. Insert `debate.png` showing both agents' per-turn detector scores against round difficulty.

| Detector | Round 1 | Round 2 | Round 3 | Total | Total FP |
| --- | --- | --- | --- | --- | --- |
| Agent A | | | | | |
| Agent B | | | | | |

Winner and tie-break, if used:

## Detector metrics by round

TODO Report true positives (fakes caught), false negatives (fakes missed), false positives (false accusations), precision, and recall. Document the agreed treatment of half credit and zero denominators.

| Detector | Round | TP | FN | FP | Precision | Recall |
| --- | --- | --- | --- | --- | --- | --- |
| Agent A | 1 | | | | | |
| Agent A | 2 | | | | | |
| Agent A | 3 | | | | | |
| Agent B | 1 | | | | | |
| Agent B | 2 | | | | | |
| Agent B | 3 | | | | | |

## Fake types

| Fake type | Planted | Caught | Half | Missed | Catch rate |
| --- | --- | --- | --- | --- | --- |

TODO Identify the least often caught type and compare the findings with the errors discussed on slide 7.

## Appeals and human decisions

| Round and turn | Issue | Evidence | Referee decision | Score effect |
| --- | --- | --- | --- | --- |

TODO Record every appeal and how the referee resolved it. Record hash verification outcomes and any invalidated turns.

## Reflection

- TODO Which fake types were hardest to catch, and how does that compare with slide 7?
- TODO Did the faker judge fairly? What could have happened without the hash commitment?
- TODO Did scores decline with difficulty? State the null hypothesis and assess whether six turns support a claim that one agent is a better detector.
- TODO What did the competition teach you about the earlier judge when the judge is also a party to the game?

## Student contributions

TODO Document each student's actual work with references to the relevant commits.

## Methodological limitations

- TODO Describe the sample size and dependence between the two turns on each topic. Discuss the effects of increasing difficulty, changing topics, and swapping roles on any comparison.
- TODO Report the approved cosine helper, model revision, thresholds, written overrides, and treatment of half credit. Explain how similarity, ambiguous matches, and referee decisions may affect classification.
- TODO Distinguish descriptive comparisons from claims of statistical superiority. State what the null hypothesis and six-turn design can support.
- TODO Disclose disputed or invalidated turns and any missing evidence. State the final convention for replay, ties, and undefined precision or recall.

## Preparing the quantitative report

After six verified turns, run the analyzer with a new output directory and the approved half-credit policy:

```sh
python tools/analyze_competition.py scoreboard.csv VERIFIED-TURNS.json \
  --half-policy separate --output-dir analysis-output
```

The command needs Matplotlib. The existing local Lesson 09 environment has version 3.11.2. The example policy is provisional. Use `separate` for slide h07's stated TP = caught and FN = missed while showing half separately. The alternative policies `detected` and `strict` count half as TP or FN respectively. Undefined ratios display as N/A. Fake-type rates use fully caught fakes divided by planted fakes. Score comparisons use the unrounded course formula. Record the approved conventions in this report.

The tool creates `analysis-summary.md` and `debate.png` in the new directory. It rejects missing, duplicate, unresolved, or mismatched turns and never edits the scoreboard or this template. Review the generated tables and evidence before copying them into this report. Complete the reflections and contribution records from actual observations. Add `--synthetic` only for separate software fixtures. Synthetic graphs and summaries are labeled and must stay outside submission artifacts.

### Verified turn manifest

Use a JSON object with `mode` set to `official` or `synthetic`, and a `turns` list containing one record per finalized turn. The human referee should prepare the manifest only after reviewing the evidence. The tool checks the recorded status and facts below. It does not authenticate the referee, reconstruct the communication chronology, or adjudicate the original answers.

| Field | Required content |
| --- | --- |
| `round`, `faker`, `detector` | Round number and agent identifiers matching the scoreboard |
| `status` | `verified` for a closed turn that may enter the analysis |
| `commitment_sha256`, `key_file` | Original commitment and path to the original revealed key bytes, within the manifest directory, such as `agent-a/keys/r1-a.json` for a root-level manifest |
| `results`, `fp` | List of `{id, status}` per fake, using `caught`, `half`, or `missed`, and the verified false-positive count |
| `evidence` | Reference to the turn evidence and referee verification |
| `appeals` | List of `{id, issue, evidence, decision, score_effect}`. Use an empty list if there were none. List appeal IDs in the scoreboard appeal cell in the same order, separated by comma and space. |

Pending decisions include the final half-credit convention, scoreboard display precision, and how invalidated or replayed turns enter the final record. The submission covers Part D only. The analyzer currently requires one referee-verified turn for every scheduled pairing. Use a full-precision score in the scoreboard so the formula can be independently checked.
