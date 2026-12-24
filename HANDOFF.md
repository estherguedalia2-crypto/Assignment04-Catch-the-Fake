# Assignment 04 audit and handoff

## Audit against printed pages 47–52

Source: Lesson 09, *Evaluating AI Agents with the Translation Loop*, Part D, printed pages 47–52 (PDF pages 48–53), and companion slides h02–h07. The course booklet and slide archive stay with the course materials.

| Pages | Requirement | Verified state |
| --- | --- | --- |
| 47–48 | Three rounds, two agents, private joint repository, required artifacts and both students’ code commits | Six turns played. Rules, tools, both agent folders, six texts and revealed keys, scoreboard, graph, tables, and analysis are present. Roni’s code push and README screenshots remain pending. |
| 49 | Private key, digest first, text second, JSON detector answer without web search, faker score and reveal, detector recomputation, two records and human review | All six ordered handoffs, exact key matches, raw score rows, and referee closures are linked in the [evidence index](evidence/README.md). No invalidated or replayed turns. |
| 50 | 1, 3, and 5 fakes, approximate lengths of 100, 150, and 200 words, required categories, cosine thresholds and score formula | Word counts were 100/101, 141/146, and 206/196. Categories and corrections are recorded in the revealed keys. The approved offline scorer used 0.75 and 0.80. The original automated classifications and all five referee overrides are preserved. The classroom digest was calculated on the original file; private workspaces supplied pre-reveal confidentiality. |
| 51 | Publicly checkable facts, one fake per sentence, a new topic per round, role swaps, winner and false-positive tie-break | Topics and role swaps match the approved schedule. Both detectors finished with 30/30 and zero false positives. The tie remains. The instructor-approved Codex substitution used Esther’s approved local relay in place of Claude peer messaging. |
| 51–52 | Mirrored readiness prompts, two tools under 150 lines, synthetic scoring test, exact scoreboard schema | Both agents replied ready after synthetic isolation tests. The hash and scorer are 21 and 146 lines respectively. The synthetic output matched the fixture. The [scoreboard](scoreboard.csv) has the required header and six reconciled rows. Roni’s independent reproducibility test remains pending. |
| 52 | Graph, TP/FN/FP, precision/recall, fake-type ranking, appeals and reflection | [debate.md](debate.md) includes official and raw results, the graph, the fake-type tie, how each appeal was resolved, and observations grounded in the recorded run. Each partner’s own reflection or sign-off remains pending. |

## Roni’s checklist

- [ ] Confirm access to the existing private repository from your own GitHub account. Give Esther your GitHub username privately if an invitation is needed.
- [ ] Make a genuine, independent code contribution, test it, and push your own commit from your account. Record the exact commit link and what you changed in the contribution section of [debate.md](debate.md).
- [ ] Independently verify the six revealed key hashes and reproduce the scoreboard, graph, and tables using [PARTNER-SETUP.md](PARTNER-SETUP.md) and the [official manifest](VERIFIED-TURNS.json). Compare the synthetic ordinary and adjudicated scorer outputs with their expected fixtures, and record the actual platform, results, and any differences.
- [ ] Review the published turn records and five referee rulings, especially the distinction between automated and adjudicated scores. Add your own reflection or review sign-off with any corrections supported by evidence.
- [ ] Review the README screenshot requirement with Esther. If original genuine captures are available, inspect and add only approved screenshots with accurate captions. Otherwise keep original captures marked pending; any genuine post-play review capture must be labeled as such. Keep credentials and private session state out of screenshots.
- [ ] Review the contribution history and final artifacts together with Esther before either partner submits the private repository link. Moodle submission remains pending and requires Esther’s direction.

Esther supervised both AI agents during the official run. Roni’s later testing and review should be documented as such, using her own work and account. The six official results are already closed.
