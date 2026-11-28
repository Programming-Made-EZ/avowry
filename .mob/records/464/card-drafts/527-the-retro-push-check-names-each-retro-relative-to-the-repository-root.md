# The retro push check names each retro relative to the repository root, never by an absolute path holding the home folder

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/check-retro-pushed.py`, `tests/test_retro_pushed_464.py` or a new test file)
- **Source:** card 464's gate (.mob/records/464/gate.md: in no-argument mode the check printed each retro by its absolute path, which holds the account's home folder, and the gate record had to rewrite it as ~), its QA review (MINOR M39: no test passes a relative path argument) and all five retro voices (D312).
- **Depends on:** 464
- **Story:** As Morgan, I want the retro push check to name each retro by its path relative to the repository root, so that its output can be pasted into a record or a log without exposing the machine's home folder.
- **Consumer value:** The check's lines are safe to commit as evidence, and they read the same on every machine.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] no-argument mode prints repository-relative paths**
     - **Given** a temporary repository with an unpushed retro under docs/retros/ dated 2026-11-27 or later
     - **When** the check runs with no argument and with `--root <repo>`
     - **Then** its line names `docs/retros/<retro>` with forward slashes, and no line holds the temporary folder's absolute path.
  2. **Scenario: [I] a relative argument is named as given**
     - **Given** a pushed retro passed as a relative path from the repository root, and the same retro passed as an absolute path
     - **When** the check runs on each
     - **Then** both lines name `docs/retros/<retro>`, the pushed line on stdout, and both exit 0.
  3. **Scenario: [E] cannot-tell lines follow the same rule**
     - **Given** a retro with no commit yet and a repository with no origin remote
     - **When** the check runs
     - **Then** each cannot-tell line names the retro relative to the root, and a path outside the repository is named as given.
- **Not in this card:** wiring the check into a git hook (a pre-push hook would refuse the very push that carries the retro); changing mob-defaults' `mob_process.py pushed-retros` (Dispatch has not cleared mob-defaults for change); any network call.
