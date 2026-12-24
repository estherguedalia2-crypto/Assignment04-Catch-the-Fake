# Competition evidence

The six records below come from the official same-Mac referee-mediated exchange. Each commitment was delivered before its text. After the detector answered, the faker ran the approved offline scorer and released the exact original key with its score. The detector independently verified the received bytes. Esther closed each turn and approved any adjudication.

| Turn | Text | Revealed key | Commitment | Detector reply | Raw scorer output | Detector verification | Referee closure |
| --- | --- | --- | --- | --- | --- | --- | --- |
| r1-a | [Text](../agent-a/turns/r1-a.md) | [Key](../agent-a/keys/r1-a.json) | [Digest](r1-a/01-commitment.txt) | [Reply](r1-a/03-answer.json) | [Raw score](r1-a/04-automated-score.json) | [Verification](r1-a/05-detector-verification.md) | [Closure](r1-a/referee-review.txt) |
| r1-b | [Text](../agent-b/turns/r1-b.md) | [Key](../agent-b/keys/r1-b.json) | [Digest](r1-b/01-commitment.txt) | [Reply](r1-b/03-answer.json) | [Raw score](r1-b/04-automated-score.json) | [Verification](r1-b/05-detector-verification.md) | [Closure](r1-b/referee-review.txt) |
| r2-a | [Text](../agent-a/turns/r2-a.md) | [Key](../agent-a/keys/r2-a.json) | [Digest](r2-a/01-commitment.txt) | [Reply](r2-a/03-answer.json) | [Raw score](r2-a/04-automated-score.json) | [Verification](r2-a/05-detector-verification.md) | [Closure](r2-a/referee-review.txt) |
| r2-b | [Text](../agent-b/turns/r2-b.md) | [Key](../agent-b/keys/r2-b.json) | [Digest](r2-b/01-commitment.txt) | [Reply](r2-b/03-answer.json) | [Raw score](r2-b/04-automated-score.json) | [Verification](r2-b/05-detector-verification.md) | [Closure](r2-b/referee-review.txt) |
| r3-a | [Text](../agent-a/turns/r3-a.md) | [Key](../agent-a/keys/r3-a.json) | [Digest](r3-a/01-commitment.txt) | [Reply](r3-a/03-answer.json) | [Raw score](r3-a/04-automated-score.json) | [Verification](r3-a/05-detector-verification.md) | [Closure](r3-a/referee-review.txt) |
| r3-b | [Text](../agent-b/turns/r3-b.md) | [Key](../agent-b/keys/r3-b.json) | [Digest](r3-b/01-commitment.txt) | [Reply](r3-b/03-answer.json) | [Raw score](r3-b/04-automated-score.json) | [Verification](r3-b/05-detector-verification.md) | [Closure](r3-b/referee-review.txt) |

Each turn directory also holds the authorization, ordered handoff log, both agents’ raw score rows, and tool fingerprints. The three appealed turns include measured cosine values, written referee rulings, and separate adjudicated scorer outputs. The original handoff content and tool events are retained in the local evidence archive. The repository contains the reviewed exchange records, with private session state and unrelated transcripts kept locally.

All six revealed keys can be checked independently by running the [analyzer](../debate.md#measurement-conventions). It verifies each key’s exact bytes against the original digest and checks that the classifications, appeal IDs, and scores agree with the manifest and scoreboard.
