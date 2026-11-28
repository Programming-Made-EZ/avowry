# The re-rank note check asks git once per folder, and its quiet edges are pinned: a subfolder --repo, a relative --repo and non-Markdown entries

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/check-rerank-note.py`, `tests/test_rerank_note_467.py` or a new test file)
- **Source:** card 467's retro voices (D314) and its QA review (MINOR Q05, Q33, Q41, Q46): the check makes one git call per retro and per note, so it takes about 40 s on the real repository at every kickoff (the architect's, developer's and QA reviewer's voices); and no test pins `--repo <subfolder>` (Q05), a relative `--repo` named as given in the not-a-git line (Q33), or that non-Markdown files and subdirectories under docs/retros/ and .mob/records/rerank/ are ignored (Q41, Q46).
- **Depends on:** 467
- **Story:** As Riley, I want the kickoff's re-rank note check to answer in a few seconds and to keep its answer when it is run from a subfolder or finds stray files, so that running it at every kickoff costs nothing and cannot mislead.
- **Consumer value:** The kickoff check is quick enough to run every time, and its result does not depend on where it is run from or on unrelated files in the folders it reads.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] one git call per folder**
     - **Given** a temporary repository with ten retros and ten notes committed in a known order
     - **When** the check runs with git calls counted (for example through GIT_TRACE)
     - **Then** it gives the same line and exit code as today and makes at most a fixed number of git log calls that does not grow with the number of files.
  2. **Scenario: [B] a subfolder and a relative --repo**
     - **Given** a passing repository, and a folder that is not a git repository
     - **When** the check runs with `--repo <a subfolder of the repository>` and with a relative `--repo` for the folder that is not one
     - **Then** the first gives the same pass line as from the root, and the second names the folder exactly as given in its not-a-git line.
  3. **Scenario: [E] stray entries are ignored**
     - **Given** a non-Markdown file and a subdirectory under docs/retros/ and under .mob/records/rerank/
     - **When** the check runs
     - **Then** neither is read as a retro or a note, and the answer is the same as without them.
- **Not in this card:** wiring the check into kickoff_check.py (mob-defaults needs a Dispatch OK); a fake git for the three other-exit rows no real git reaches.
