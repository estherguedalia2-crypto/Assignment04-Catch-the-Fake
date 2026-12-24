# Assignment 04 – Catch the Fake

Two students oversee two agents that alternate planting and detecting factual errors over three rounds. The rules follow Part D, printed pages 47–52 of the Lesson 09 booklet, and slides h02–h07 of the Lesson 09 deck, in the HTML member `L08-Evals-Translation-Loop_slides.html` of `L09-Evals-Translation-Loop_slides.zip`.

- [RULES.md](RULES.md) defines the competition.
- [Agent A](agent-a/ROLE.md) and [Agent B](agent-b/ROLE.md) have mirrored roles and their own `keys/` and `turns/`.
- `tools/` contains the two required offline CLIs and the supplemental analysis tool.
- [scoreboard.csv](scoreboard.csv) has the course header and awaits verified turns.
- [debate.md](debate.md) is the analysis template. Generate `debate.png` after play.
- [Implementation decisions](IMPLEMENTATION-DECISIONS.md) records open questions and script verification checks.

## Proposed two-computer setup

Run one agent per computer with separate accounts or local session stores. Use fresh sessions without shared memory or synced workspaces. Each agent accesses its own keys and turns plus approved shared messages. The faker holds its unrevealed key and sends the digest before the text. The detector receives the full key with the score and verifies it. The course offers a GitHub mailbox for two computers. Confirm the transport before play and keep credentials and private session state outside shared storage.

The slides specify Claude Code. Codex is available for project preparation. Instructor approval is required before using Codex for either competitor.

Git tracks only paths explicitly allowed in `.gitignore`. Per-agent key and turn directories contain tracked placeholder paths and ignore their working contents. The legacy root `keys/` and `turns/` are ignored. Review the contents of every file before staging. Add exact paths only for approved mailbox messages, reviewed turn texts, verified revealed keys, and submission screenshots. See [COMPETITION-PROTOCOL.md](COMPETITION-PROTOCOL.md).

## Project checklist

- [x] Document official rules and mirrored roles, create per-agent directories, and set the scoreboard header.
- [ ] TODO Confirm tool identity, scoring edge cases, runtime, transport, and submission scope.
- [x] Implement the two Python tools and verify them with offline synthetic software tests.
- [ ] TODO Check isolation and transport with dummy data before introducing competition keys.
- [ ] TODO Run the six official turns. Preserve approved evidence of the commitment, answer, score, reveal, verification, and any appeal.
- [ ] TODO Reconcile scores and record referee decisions. Calculate totals and apply the published tie-break.
- [ ] TODO Produce `debate.png` and complete the metrics, tables, and reflections in `debate.md`.
- [ ] TODO Review the submission for private material. Submit the private GitHub repository link with both students' genuine contributions in commit history.

## Assignment 04 submission

Due **December 30, 2026 at 23:59**, as listed in the [Assignment 04 submission activity](https://lemida.biu.ac.il/mod/assign/view.php?id=3344949). Part D is the pair competition. The classroom exercise and optional bonus have separate activities.

Submit the private repository link through the Assignment 04 activity. The checked submission includes the rules, Python tools, both agent folders, six turn texts and revealed keys, the completed scoreboard, `debate.png`, `debate.md`, and this README with actual screenshots. Both partners must contribute code and push from their own accounts so the joint work is visible in Git history.

### Competition screenshots

TODO Embed reviewed screenshots from the real competition and caption what each demonstrates. Suggested captures show an ordered commitment and reveal with digest verification and the completed scoreboard or graph. Part D requires screenshots in the README and gives no fixed count. Capture actual work, redact credentials and unrelated private material, and keep all unrevealed keys out of the images.

## Run the tools locally

Use [PARTNER-SETUP.md](PARTNER-SETUP.md) for helper fingerprints, platform-specific commands, and the synthetic verification procedure. The optional `--adjudication RULINGS.json` flag uses the sidecar schema documented in [scoring conventions](IMPLEMENTATION-DECISIONS.md#phase-6-scoring-conventions).
