# Assignment 04 — Catch the Fake

Six official turns are complete. Agent A and Agent B each scored **30/30** as detector, with **zero false positives** each. The published tie-break leaves a tie. The automated totals before referee review were **23/30 for Agent A** and **28/30 for Agent B**. Esther accepted five factually correct answers that the automated correction threshold had classified as half credit.

![Final detector scores. Both agents scored 10 in each round.](debate.png)

- [Final scoreboard](scoreboard.csv), [numerical analysis and appeals](debate.md), and [verified manifest](VERIFIED-TURNS.json).
- [Evidence index](evidence/README.md) with all six texts, revealed keys, exact detector replies, raw scores, and independent SHA-256 verification.
- [Rules](RULES.md), [competition protocol](COMPETITION-PROTOCOL.md), and [offline helper setup](PARTNER-SETUP.md).
- [Pages 47–52 audit and partner handoff](HANDOFF.md).

## How the competition ran

The instructor approved Codex and the local Lesson 09 scoring helper, as confirmed by Esther. Esther refereed a same-Mac local handoff between two separate Codex setups. Both passed synthetic file-access and network checks before play. Each turn used a fresh context in its agent’s separate session store. The detector could access the current turn materials, with web search and shell network access disabled. The commitment was delivered before the text, and the original key was revealed with the score after the detector replied. Both agents recorded the raw score. Esther reviewed and closed every turn.

| Round | Topic | Turns |
| --- | --- | --- |
| 1 | History of the Internet | [r1-a](evidence/r1-a/referee-review.txt), [r1-b](evidence/r1-b/referee-review.txt) |
| 2 | History of Apple | [r2-a](evidence/r2-a/referee-review.txt), [r2-b](evidence/r2-b/referee-review.txt) |
| 3 | Evolution of Artificial Intelligence | [r3-a](evidence/r3-a/referee-review.txt), [r3-b](evidence/r3-b/referee-review.txt) |

## Screenshots and submission status

The figure above was generated from the six approved results. Original competition screenshots are pending. The repository contains genuine text evidence, including the [final-turn handoff log](evidence/r3-b/handoff.log) and [detector verification](evidence/r3-b/05-detector-verification.md).

Roni’s independent code push, testing and review are pending. Each partner should confirm their own contribution and reflection. Moodle submission remains pending. Part D uses the separate [Assignment 04 activity](https://lemida.biu.ac.il/mod/assign/view.php?id=3344949), with the deadline recorded as **December 30, 2026 at 23:59**.
