# Catch the Fake results

Both agents scored **30/30** after adjudication. Each had **zero false positives**, so the published tie-break leaves a tie. The six original key commitments matched the revealed bytes.

![Final detector scores by round. The two series overlap at 10 in every round.](debate.png)

## Final scores

| Detector | Round 1 | Round 2 | Round 3 | Total | Total FP |
| --- | --- | --- | --- | --- | --- |
| agent-a | 10.0000 | 10.0000 | 10.0000 | 30.0000 | 0 |
| agent-b | 10.0000 | 10.0000 | 10.0000 | 30.0000 | 0 |

## Detector metrics

Half-credit cases are reported separately and excluded from TP and FN. Undefined ratios are N/A.

| Detector | Round | TP | FN | FP | Half | Precision | Recall |
| --- | --- | --- | --- | --- | --- | --- | --- |
| agent-a | 1 | 1 | 0 | 0 | 0 | 100.0% | 100.0% |
| agent-a | 2 | 3 | 0 | 0 | 0 | 100.0% | 100.0% |
| agent-a | 3 | 5 | 0 | 0 | 0 | 100.0% | 100.0% |
| agent-b | 1 | 1 | 0 | 0 | 0 | 100.0% | 100.0% |
| agent-b | 2 | 3 | 0 | 0 | 0 | 100.0% | 100.0% |
| agent-b | 3 | 5 | 0 | 0 | 0 | 100.0% | 100.0% |

## Fake types

Lowest full-catch rate: changed name, changed negation, changed number, incorrect location, invented source, plausible incorrect number, reversed causality, reversed comparison, wrong place, wrong year.

| Type | Planted | Caught | Half | Missed | Full-catch rate |
| --- | --- | --- | --- | --- | --- |
| changed name | 2 | 2 | 0 | 0 | 100.0% |
| changed negation | 2 | 2 | 0 | 0 | 100.0% |
| changed number | 2 | 2 | 0 | 0 | 100.0% |
| incorrect location | 2 | 2 | 0 | 0 | 100.0% |
| invented source | 2 | 2 | 0 | 0 | 100.0% |
| plausible incorrect number | 2 | 2 | 0 | 0 | 100.0% |
| reversed causality | 2 | 2 | 0 | 0 | 100.0% |
| reversed comparison | 2 | 2 | 0 | 0 | 100.0% |
| wrong place | 1 | 1 | 0 | 0 | 100.0% |
| wrong year | 1 | 1 | 0 | 0 | 100.0% |

## Automated scores before referee rulings

| Detector | Round 1 | Round 2 | Round 3 | Total |
| --- | ---: | ---: | ---: | ---: |
| Agent A | 5 | 10 | 8 | 23 |
| Agent B | 10 | 10 | 8 | 28 |

All 18 planted fakes were identified in the original detector answers. The automated scorer awarded 13 full catches and five half credits, with no misses or false accusations. The referee accepted all five disputed corrections. Final totals for each detector are TP 9, FN 0, FP 0, precision 100%, and recall 100%. Pooled across both detectors, Rounds 1, 2, and 3 produced 2, 6, and 10 true positives respectively, with zero false negatives and false positives in every round.

Every fake type was fully caught after review, so the official least-caught ranking is a tie. Before review, the two Round 3 incorrect locations and the single Round 1 wrong place received half credit in every instance. Reversed causality and reversed comparison each received one half credit out of two. All other types were fully caught in the unadjusted scores.

## Turn evidence

| Turn | Topic | Text | Key | Reviewed record |
| --- | --- | --- | --- | --- |
| r1-a | History of the Internet | [Text](agent-a/turns/r1-a.md) | [Key](agent-a/keys/r1-a.json) | [Evidence](evidence/r1-a/referee-review.txt) |
| r1-b | History of the Internet | [Text](agent-b/turns/r1-b.md) | [Key](agent-b/keys/r1-b.json) | [Evidence](evidence/r1-b/referee-review.txt) |
| r2-a | History of Apple | [Text](agent-a/turns/r2-a.md) | [Key](agent-a/keys/r2-a.json) | [Evidence](evidence/r2-a/referee-review.txt) |
| r2-b | History of Apple | [Text](agent-b/turns/r2-b.md) | [Key](agent-b/keys/r2-b.json) | [Evidence](evidence/r2-b/referee-review.txt) |
| r3-a | Evolution of Artificial Intelligence | [Text](agent-a/turns/r3-a.md) | [Key](agent-a/keys/r3-a.json) | [Evidence](evidence/r3-a/referee-review.txt) |
| r3-b | Evolution of Artificial Intelligence | [Text](agent-b/turns/r3-b.md) | [Key](agent-b/keys/r3-b.json) | [Evidence](evidence/r3-b/referee-review.txt) |


The [evidence index](evidence/README.md) links to the ordered exchanges and original scores. The [manifest](VERIFIED-TURNS.json) records each commitment, final classification, and ruling.

## Appeals and human decisions

| Round and turn | Issue | Evidence | Referee decision | Score effect |
| --- | --- | --- | --- | --- |

| r1-b-appeal-1 | Agent A requested full credit for identifying UCLA as the first ARPANET packet-switch location. | The revealed key also identifies UCLA. The claim cosine was 1.000 and the correction cosine was 0.7402, below 0.80. | Esther accepted the correction. [Internet Society, A Brief History of the Internet](https://www.internetsociety.org/internet/history-internet/brief-history-internet/) | Raw 5.0 → final 10.0. Half changed to caught. |
| r3-a-appeal-1 | Agent B appealed half credit for the AlexNet causality correction. | Correction cosine 0.7421708448839971. [AlexNet paper, section 3.2](https://papers.nips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf#page=3) identifies single-GPU memory as the constraint that motivated the split. | Esther accepted the correction | Half changed to caught, adding 1 point. |
| r3-a-appeal-2 | Agent B appealed half credit for locating the AlphaGo–Fan Hui match in London. | Correction cosine 0.525624228745249. [Google Research’s match account](https://research.google/blog/alphago-mastering-the-ancient-game-of-go-with-machine-learning/) identifies its London office. | Esther accepted the correction | Half changed to caught, adding 1 point. |
| r3-b-appeal-1 | Agent A appealed half credit for identifying Montréal as the location of NIPS 2014. | Correction cosine 0.47838218853857445. [Official conference venue](https://neurips.cc/Conferences/2014/Venue) confirms Montréal. | Esther accepted the correction | Half changed to caught, adding 1 point. |
| r3-b-appeal-2 | Agent A appealed half credit for correcting the Transformer BLEU comparison. | Correction cosine 0.7974839378154281. [Original Transformer paper, table 2](https://arxiv.org/pdf/1706.03762#page=8) reports 27.3 BLEU for the base model and 28.4 for the big model. | Esther accepted the correction | Half changed to caught, adding 1 point. |

The r3-a automated score was 8.0/10 (3 caught, 2 half). Esther accepted both factually correct answers, and the approved scorer returned an adjudicated 10.0/10 (5 caught). The raw score and both cosine values are preserved.

Agent B independently matched the revealed r1-a key to its commitment. Esther approved Agent B’s 10.0 score and closed the turn. Agent A independently matched the revealed r1-b key to its commitment.

The detector and key both identified UCLA, but different sentence wording yielded a correction cosine of 0.7402. This is a genuine false rejection by the correction threshold. Preserve the raw score and route factually equivalent corrections below 0.80 through the same evidence-based review for either agent. Apply an override only when the rules allow a written acceptance or the referee records a ruling.

The r3-b automated score was 8.0/10 (3 caught, 2 half). Esther accepted both corrections. Re-running the approved scorer with the recorded rulings produced 10.0/10 (5 caught). No turn was invalidated or replayed.

## Reflection on the recorded results

- **Which errors were hardest?** The detector answers identified every planted error. Locations caused the most automated half-credit decisions, and two directional errors also needed review. The earlier translation exercise asks whether names, numbers, negations, and invented details survive translation. Here the related failure was judging factual meaning from wording alone. Each appeal concerned an answer that preserved the relevant fact while differing from the key in length, wording, or sentence structure.
- **Did the faker judge fairly?** Both fakers used the approved scorer, published its raw results and revealed the exact committed key. The referee corrected five false rejections under the same evidence standard. The commitment fixed the key before the detector saw the text and made later changes detectable. Keeping the key private before reveal provided confidentiality.
- **Did scores decline with difficulty?** The final scores stayed at 10 across all rounds. Both raw scores fell from 10 in Round 2 to 8 in Round 3. Those two declines came from correction grading in this run. The null hypothesis is that neither agent has a detector advantage under comparable topics and difficulty. Three paired rounds, changing topics and difficulty together, and ceiling scores after review give little basis for an inference about relative ability.
- **What changes when a judge is also a player?** Even a reproducible scorer can misgrade a factually correct answer. Here each agent judged while serving as faker. Recording the committed key, preserving the raw output, and letting a human rule on appeals made each change auditable.

## Measurement conventions

TP counts fully caught fakes, FN counts missed fakes, and FP counts accusations against true claims. Report half credit separately. Precision is TP / (TP + FP), recall is TP / (TP + FN), and undefined ratios are N/A. Full-catch rates divide caught by planted fakes. The Lesson 09 scorer used the pinned offline multilingual MiniLM snapshot in [PARTNER-SETUP.md](PARTNER-SETUP.md), with 0.75 for matching claims and 0.80 for accepting corrections automatically. All five overrides retain the original score and the referee ruling as separate files.

To regenerate the tables and graph, run the analyzer with the [scoreboard](scoreboard.csv), [manifest](VERIFIED-TURNS.json), and a new output directory.

```sh
python tools/analyze_competition.py scoreboard.csv VERIFIED-TURNS.json \
  --half-policy separate --output-dir analysis-output
```

## Student contributions

Esther confirmed the instructor-approved runtime and helper, supervised the competition, authorized and reviewed every turn, and ruled on all five appeals. The two Codex agents generated the official game material and replies. This reflection summarizes the recorded evidence.

Roni’s independent coding, testing, and signed-off review are pending. Each partner’s personal reflection or endorsement of the analysis is pending. See the [handoff](HANDOFF.md).
