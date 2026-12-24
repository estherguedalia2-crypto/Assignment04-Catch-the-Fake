# Assignment 04 – Catch the Fake

Two students oversee two agents that alternate planting and detecting factual errors over three rounds. The rules follow slides h02–h07 of the Lesson 09 deck, in the HTML member `L08-Evals-Translation-Loop_slides.html` of `L09-Evals-Translation-Loop_slides.zip`.

- [RULES.md](RULES.md) defines the competition.
- [Agent A](agent-a/ROLE.md) and [Agent B](agent-b/ROLE.md) have mirrored roles and their own `keys/` and `turns/`.
- `tools/` is reserved for the two offline CLIs.
- [scoreboard.csv](scoreboard.csv) has the course header and awaits verified turns.
- [debate.md](debate.md) is the analysis template. Generate `debate.png` after play.
- [Implementation decisions](IMPLEMENTATION-DECISIONS.md) records open questions and script verification checks.

## Proposed two-computer setup

Run one agent per computer with separate accounts or local session stores. Use fresh sessions without shared memory or synced workspaces. Each agent accesses its own keys and turns plus approved shared messages. The faker holds its unrevealed key and sends the digest before the text. The detector receives the full key with the score and verifies it. The course offers a GitHub mailbox for two computers. Confirm the transport before play and keep credentials and private session state outside shared storage.

The slides specify Claude Code. Codex is available for project preparation. Instructor approval is required before using Codex for either competitor.

Git tracks only paths explicitly allowed in `.gitignore`. Per-agent key and turn directories contain tracked placeholder paths and ignore their working contents. The legacy root `keys/` and `turns/` are ignored. Review the contents of every file before staging. Add exact paths for authorized public-to-the-match messages and reviewed evidence once the sharing policy is settled.

## Project checklist

- [x] Document official rules and mirrored roles, create per-agent directories, and set the scoreboard header.
- [ ] TODO Confirm tool identity, scoring edge cases, runtime, transport, and submission scope.
- [x] Implement the two Python tools and verify them with offline synthetic software tests.
- [ ] TODO Check isolation and transport with dummy data before introducing competition keys.
- [ ] TODO Run the six official turns. Preserve approved evidence of the commitment, answer, score, reveal, verification, and any appeal.
- [ ] TODO Reconcile scores and record referee decisions. Calculate totals and apply the published tie-break.
- [ ] TODO Produce `debate.png` and complete the metrics, tables, and reflections in `debate.md`.
- [ ] TODO Review the submission for private material. Submit the private GitHub repository link with both students' genuine contributions in commit history.

The Part 2 submission includes rules, tools, per-agent folders, `scoreboard.csv`, `debate.png`, and `debate.md`. Confirm whether the game should sit under `debate/` in the submission repository and whether the separately listed Part 1 deliverables are in scope.

## Run the tools locally

Use [PARTNER-SETUP.md](PARTNER-SETUP.md) for helper fingerprints, platform-specific commands, and the synthetic verification procedure. The optional `--adjudication RULINGS.json` flag uses the sidecar schema documented in [scoring conventions](IMPLEMENTATION-DECISIONS.md#phase-6-scoring-conventions).
