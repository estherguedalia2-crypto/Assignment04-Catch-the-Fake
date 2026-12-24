# Portable offline scorer setup

## Course helper and local reference

Slide h06 of `L09-Evals-Translation-Loop_slides.zip` (member `L08-Evals-Translation-Loop_slides.html`) references `../L08/judge_tools.py`. Slide b06 in that deck specifies normalized embeddings from multilingual MiniLM and dot product. Its setup prompt asks students to write the helper. No exact Lesson 08 file was found in the local course folders or in the ZIP members inspected. Instructor confirmation is pending.

The existing scorer imports `embed_texts` and `cosine_similarity` from the local Lesson 09 helper. It uses the same model family as b06, computes cosine by dividing the dot product by the vector norms, and loads a pinned snapshot on CPU in offline mode. This establishes agreement with the documented cosine method. Source identity with the Lesson 08 file remains unverified. No alternate model or similarity method was introduced.

These fingerprints identify the **Lesson 09 reference tested locally**. Use them only if the instructor confirms this reference. If the instructor supplies a different helper, stop and review its API, dependencies, and fixture output before using it with the scorer.

| File | SHA-256 |
| --- | --- |
| `judge_tools.py` | `ec93ffa043de2a335485d3b090ae8469c9454b8211918f8d1d2e769b6372a5bd` |
| `translation_eval.py` | `564a5ee402aac77d595393460d215c53b8c42ab4fad8031022c1e544ebe3c64e` |

- Python requirement declared by the helper is **3.14 or later**. The tested interpreter is **CPython 3.14.0**.
- Direct dependency pins are `rapidfuzz==3.14.7`, `sentence-transformers==6.3.0`, `huggingface-hub==2.7.0`, `transformers==5.27.1`, and `torch==2.15.0`. These are direct pins. Prepare a platform-specific resolved dependency manifest or wheelhouse after approval.
- Model is `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, revision `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`, using CPU inference. The expected Hugging Face cache contains the `models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/<revision>` layout and all referenced blobs. Preserve the cache links or materialize the snapshot files when transferring between filesystems. Check the model artifact fingerprints against the source machine before verification.

## Before running

Once approved, obtain the helper files through the agreed course channel. Place them together in a local `course-helper/` folder, which Git ignores. Use an existing compatible virtual environment or prepare `.venv/` from approved platform-specific wheels using offline installation. Check the interpreter and package versions against the list above. Use an existing cache or a separately approved local copy under `model-cache/`. There were no downloads or installations in Phase 8A.

Commands below assume the project root as the current directory and a prepared `.venv/`. Substitute your own local relative paths if needed.

### macOS

Apple Silicon execution was verified with the existing Lesson 09 environment and cache. Fresh environment provisioning and Intel macOS have not been verified.

```sh
fixture=tests/fixtures/synthetic
export PYTHONPATH=./course-helper
export HF_HUB_CACHE=./model-cache
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
.venv/bin/python -B --version
shasum -a 256 course-helper/judge_tools.py course-helper/translation_eval.py
.venv/bin/python -B tools/keyhash.py "$fixture/key.json"
.venv/bin/python -B tools/score_turn.py "$fixture/key.json" "$fixture/answer.json"
.venv/bin/python -B tools/score_turn.py "$fixture/key.json" "$fixture/answer.json" --adjudication "$fixture/ruling.json"
```

### Windows PowerShell

**Unverified on Windows.** Confirm compatible Python 3.14 wheels for the partner's architecture, especially PyTorch. Verify the snapshot is readable under the Windows cache layout. Escalate a missing wheel or cache artifact before proceeding.

```powershell
$Fixture = 'tests/fixtures/synthetic'
$env:PYTHONPATH = (Resolve-Path './course-helper').Path
$env:HF_HUB_CACHE = (Resolve-Path './model-cache').Path
$env:HF_HUB_OFFLINE = '1'
$env:TRANSFORMERS_OFFLINE = '1'
& ./.venv/Scripts/python.exe -B --version
Get-FileHash -Algorithm SHA256 -Path './course-helper/judge_tools.py','./course-helper/translation_eval.py'
& ./.venv/Scripts/python.exe -B tools/keyhash.py "$Fixture/key.json"
& ./.venv/Scripts/python.exe -B tools/score_turn.py "$Fixture/key.json" "$Fixture/answer.json"
& ./.venv/Scripts/python.exe -B tools/score_turn.py "$Fixture/key.json" "$Fixture/answer.json" --adjudication "$Fixture/ruling.json"
```

## Cross-computer acceptance check

All files in `tests/fixtures/synthetic/` are software test data or expected assertions. Preserve the key bytes during transfer. The tracked fixture uses LF line endings, enforced by `.gitattributes` on checkout.

1. Compare the helper fingerprints and pinned model revision on both computers.
2. Compare each digest to `expected-sha256.txt`. On Windows, compare hex case-insensitively if also using `Get-FileHash`.
3. Compare the parsed JSON outputs to `expected-score.json` and `expected-ruling-score.json`. Compare fields, classifications, counts, and numeric scores. JSON formatting and key order can differ.
4. Record the OS, architecture, dependency versions, and pass or fail in a local setup log. If either machine disagrees, resolve the difference before sharing official results. This fixture verifies the basic path and referee override. It does not establish cross-platform equivalence for examples near the cosine thresholds.

## Proposed initial commit

Review these exact paths again before staging. Keep the initial commit limited to the scaffold, tools, setup instructions, and synthetic fixtures.

```text
.gitattributes
.gitignore
IMPLEMENTATION-DECISIONS.md
PARTNER-SETUP.md
README.md
RULES.md
agent-a/ROLE.md
agent-a/keys/.gitkeep
agent-a/turns/.gitkeep
agent-b/ROLE.md
agent-b/keys/.gitkeep
agent-b/turns/.gitkeep
debate.md
scoreboard.csv
tests/fixtures/synthetic/answer.json
tests/fixtures/synthetic/expected-ruling-score.json
tests/fixtures/synthetic/expected-score.json
tests/fixtures/synthetic/expected-sha256.txt
tests/fixtures/synthetic/key.json
tests/fixtures/synthetic/ruling.json
tools/keyhash.py
tools/score_turn.py
```

Keep the local handoff, helper distribution, package and model caches, credentials, private session state, and real competition keys outside the proposed commit. Repository creation and partner invitation remain pending.
