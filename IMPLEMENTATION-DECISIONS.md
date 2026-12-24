# Open implementation decisions

The course contracts are in slides h03, h04, and h06. The decisions below remain open.

| Area | Decision to resolve |
| --- | --- |
| Reference helper | Confirm whether the local Lesson 09 `judge_tools.py` is the intended version of the Lesson 08 helper and how to supply its dependencies and pinned local model. |
| Key hashing | Confirm stdout digest formatting, CLI errors and exit codes, and byte-preserving key transfer. The course specifies hashing the file. |
| JSON validation | Confirm the exact schema and handling of missing corrections, extra fields, duplicates, and malformed inputs. |
| Claim assignment | Set rules for duplicate claims, ambiguous matches, and multiple claims competing for one fake or one claim matching several fakes. |
| False positives | Decide how the two-file CLI will distinguish accusations against true statements from unmatched or malformed answers. |
| Written acceptance | Decide how the scorer receives or records a faker's written acceptance of a correction below the threshold. |
| Scorer output | Confirm per-fake output format and score precision or rounding. |
| Invalidation and appeals | Confirm how invalidated turns affect the scoreboard and totals, whether they are replayed, and how appeal changes are recorded. |
| Analysis | Confirm how half credit enters binary TP/FN, zero-denominator conventions, how to identify the weakest fake type, and ranking when agents remain tied after the FP tie-break. |
| Runtime and transport | Obtain instructor approval for any Codex competitor. Confirm transport, how the two scoreboard copies are reconciled, and how to exchange and retain revealed keys and evidence safely. |
| Submission | Part D is the pair submission. Submit the private GitHub link in the Assignment 04 activity. Review exact evidence paths before sharing. |

## Script verification checklist

### keyhash.py

- [ ] TODO Verify the single positional file argument in `tools/keyhash.py FILE`.
- [ ] TODO Compare the digest against a standard SHA-256 tool using a fixture.
- [ ] TODO Verify that a changed file fails the commitment check and that a byte-identical received file passes.
- [ ] TODO Verify agreed output and error behavior.
- [ ] TODO Count physical lines and verify a maximum of 150.

### score_turn.py

- [ ] TODO Verify `tools/score_turn.py KEY.json ANSWER.json` and test a made-up key and answer as required by h06.
- [ ] TODO Verify use of the approved cosine helper and identical output on repeated runs with the same inputs.
- [ ] TODO Test the inclusive 0.75 claim and 0.80 correction thresholds and the agreed written-acceptance path.
- [ ] TODO Verify caught, half, missed, and false-positive accounting, including wrong or missing corrections.
- [ ] TODO Verify the 0–10 formula for N = 1, 3, and 5, including full credit, partial credit, one point per false accusation, and the zero floor.
- [ ] TODO Verify agreed duplicate, ambiguous, invalid input, and output behavior.
- [ ] TODO Count physical lines and verify a maximum of 150.

## Phase 6 scoring conventions

These are local implementation decisions for review. The deck specifies the thresholds, classifications, score formula, written faker acceptance, and human appeals.

- Key and answer inputs use JSON. Reject duplicate JSON fields, duplicate fake IDs, repeated claims after case and whitespace normalization, empty claims, and wrong types. An absent, null, or blank correction earns half credit if the claim matches. Validate the round and its required fake count.
- Match one answer to at most one fake and one fake to at most one answer. Rank eligible pairs by descending claim cosine, then answer order and fake order on ties. This is a deterministic greedy convention.
- The two JSON inputs cannot establish whether every unmatched accusation was about a true statement. Require an explicit human referee ruling for each unmatched answer. Count a confirmed false accusation once. Exclusion covers a duplicate paraphrase or out-of-scope answer without a penalty. The CLI stops on unresolved claims.
- The optional `--adjudication FILE.json` takes a JSON list of records with exactly `answer` (one-based detector answer index), `actor` (`faker` or `referee`), `decision`, and `reason` (nonempty written basis). One decision per answer is supported. A faker may use `accept_correction` on a matched answer with a nonblank correction. A referee may use `accept_correction` or `reject_correction` on a matched answer, `false_positive` for a verified accusation against a true claim, or `exclude` to remove an answer without penalty. A confirmed false positive is removed before cosine matching and charged once, even if its wording resembles a fake. Record the written basis and preserve the original answer. The sidecar is a record of a human decision, and its author must be verified outside the script. Other appeal remedies, including invalidation, remain part of the referee procedure.
- Score output is JSON with per-fake classifications, counts, and the raw numeric score. Keep any display rounding outside the scoring tool.
- Reuse the local Lesson 09 `judge_tools.py` embedding and cosine imports with its pinned offline model. The referenced Lesson 08 file was not located. The verified Lesson 09 copy is the local reference for implementation pending instructor confirmation of source identity.
