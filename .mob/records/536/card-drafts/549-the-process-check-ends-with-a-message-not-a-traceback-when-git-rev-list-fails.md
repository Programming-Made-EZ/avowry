# The process check ends with a message, not a traceback, when git rev-list fails

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/mob_process.py`, tests under `tests/`)
- **Source:** card 536's slice Note 2 and its retro (the architect's voice, .mob/records/536/retro-voices/architect.md): when `git rev-list` fails with CalledProcessError, `scripts/mob_process.py check` ends with a Python traceback instead of a `::error::mob-process:` line; card 536 kept today's behaviour on purpose and raised it at the retro.
- **Depends on:** none
- **Story:** As Riley, I want a failing git rev-list inside the process check to end with one readable error line and exit 1, so that a broken repository state stops a push with a reason instead of a stack trace.
- **Consumer value:** A push refused by the hook says why in one line, as every other check failure does.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] a failing rev-list gives one error line**
     - **Given** a git callable whose rev-list call raises CalledProcessError with return code 128
     - **When** `scripts/mob_process.py check` runs
     - **Then** it prints exactly one line starting `::error::mob-process: check could not read its input:` naming the rev-list call, prints no traceback, and exits 1.
  2. **Scenario: [B] other git failures keep their messages**
     - **Given** each of today's handled git failures (the unreadable-input rows in tests/test_mob_process.py)
     - **When** the check runs
     - **Then** their output and exit codes are unchanged.
  3. **Scenario: [E] an unexpected exception still surfaces**
     - **Given** a git callable that raises an exception that is not CalledProcessError or OSError
     - **When** the check runs
     - **Then** it is reported as unreadable input with the exception's name, with no traceback.
- **Not in this card:** card 541 (the annotated tag); what the check enforces.
