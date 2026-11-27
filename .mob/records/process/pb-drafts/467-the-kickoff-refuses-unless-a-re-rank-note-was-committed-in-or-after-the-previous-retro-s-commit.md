# The kickoff refuses unless a re-rank note was committed in or after the previous retro's commit

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/check-rerank-note.py`, `docs/mob/STARTUP.md` section 5, its tests under `tests/`)
- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 3 ("kickoff_check refusing unless a re-rank note is newer than the previous retro"). Card 201's retro wrote its note `.mob/records/rerank/2026-11-27-card-201-retro.md` inside the retro, so "newer" is read as git order, not clock time.
- **Depends on:** none
- **Story:** As Riley, I want the facilitator's kickoff step to run a check that a re-rank note follows the previous retro, so that the mob never starts a card from an order nobody re-ranked after the last retro.
- **Consumer value:** The next card is picked from a board that was re-ranked after the last retro, and the proof is a committed note, not a remembered step.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] no note, then a note**
     - **Given** a temporary git repository with a retro `docs/retros/card-N-DATE.md` committed and no file under `.mob/records/rerank/`
     - **When** `python scripts/check-rerank-note.py --repo R` runs, then a note is committed in the same commit as the retro or a later one and it runs again
     - **Then** the first run exits 1 naming the retro, and the second exits 0.
  2. **Scenario: [B][E] a note older than the retro, a note never committed**
     - **Given** a note committed before the newest retro's commit, and a note that exists in the working tree but is not committed
     - **When** the script runs on each
     - **Then** both exit 1 (each message says which: "older than the retro" or "not committed"); clock times and file modification times play no part in the answer.
  3. **Scenario: [M][I] the previous retro is the newest by commit, and the runbook names the check**
     - **Given** several retros committed in different orders and `docs/mob/STARTUP.md`
     - **When** the script runs and a guard test reads section 5 of the runbook
     - **Then** the previous retro is the one whose newest commit is latest in history, and the runbook's kickoff step says to run `python scripts/check-rerank-note.py --repo .` next to `kickoff_check.py` and stop when it exits 1; the test fails when that sentence is missing.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`; `kickoff_check.py` is not changed, because Dispatch has not cleared it for change; this check runs beside it); the content of a re-rank note; applying the re-rank itself (`scripts/board/rerank.py`, card 462).
- **Done when:**

    python -m unittest tests.test_rerank_note_467
