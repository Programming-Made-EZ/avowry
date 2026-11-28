# A committed refactor comparison script runs a checker before and after a refactor on the same fixtures and reports any byte difference

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/compare-refactor.py` (new), its tests under `tests/`)
- **Source:** card 466's retro voices (test author and developer, D310) and card 463's: each refactor seat rebuilt its own throw-away harness to compare old and new output byte for byte; on both cards that harness caught a slip no test saw (card 463 a word-boundary escape turned into a control character, card 466 a "\n" written as a real newline), but QA could not re-run it because it was never committed.
- **Depends on:** 466
- **Story:** As Morgan, I want a committed script that runs a checker's old and new versions on the same fixture set and reports any difference in stdout, stderr or exit code, so that a refactor's "behaviour unchanged" claim can be re-run by the reviewer and not only trusted.
- **Consumer value:** A non-author can repeat the refactor's comparison in one command, and the record of a refactor names a result anyone can check.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] identical versions pass**
     - **Given** two copies of a script that behave the same and a folder of fixture argument lists
     - **When** `python scripts/compare-refactor.py <old> <new> <fixtures>` runs
     - **Then** it prints one line per fixture marked identical and exits 0.
  2. **Scenario: [B][E] any byte difference is named**
     - **Given** a new version that differs only in one stderr byte, one that differs only in its exit code, and one that differs only in a control character on stdout
     - **When** the script runs on each
     - **Then** each exits 1 and names the fixture and the stream (stdout, stderr or exit code) that differs.
  3. **Scenario: [I] tracebacks are compared without their line numbers**
     - **Given** an old and a new version that both raise the same uncaught error at different line numbers
     - **When** the script runs with `--ignore-traceback-lines`
     - **Then** the fixture is reported identical, and without the flag it is reported as differing on stderr.
- **Not in this card:** running it automatically in the gate; comparing anything but command-line output.
