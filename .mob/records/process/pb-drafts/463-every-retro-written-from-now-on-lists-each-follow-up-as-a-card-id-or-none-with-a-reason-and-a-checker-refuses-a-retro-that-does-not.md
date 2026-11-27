# Every retro written from now on lists each follow-up as a #id or "none: reason", and a checker refuses a retro that does not

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`checklists/done-retro.md`, `scripts/check-retro-followups.py`, its tests under `tests/`)
- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) ("build the retro/re-rank/top-card checks test-first") and Decider D291 step 2, check 1: four retros (165, 169, 171, 172) left follow-ups that no card carried until card 201's retro filed them by hand.
- **Depends on:** none
- **Story:** As Morgan, I want every retro written from now on to list each follow-up as a card `#id` or `none: <reason>`, checked by a script, so that a follow-up I reviewed is never left in prose that nobody files.
- **Consumer value:** A retro that names a follow-up without a card cannot be marked complete, so the next re-rank starts from a board that holds every follow-up the mob found.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O][E] each follow-up line is a #id or a reasoned none**
     - **Given** a retro under `docs/retros/` dated 2026-11-27 or later with a "Named limits and follow-ups" section
     - **When** `python scripts/check-retro-followups.py <retro>` runs
     - **Then** a section with no follow-up lines, a line carrying neither a `#<digits>` nor a `none: <a reason of at least 3 words>`, and a bare `none` each exit 1 naming the line; a section whose every bullet line carries a `#id` or a reasoned `none: ...` exits 0; a retro with no such section exits 1.
  2. **Scenario: [M][B] many retros, older ones left as written**
     - **Given** the `docs/retros/` folder with retros dated before 2026-11-27 (history, kept as written) and one new retro
     - **When** the script runs with no argument
     - **Then** it checks only the retros dated 2026-11-27 or later, exits 1 naming each failing file and line, and exits 0 on the real folder as it stands (card 201's retro already passes).
  3. **Scenario: [I] the checklist names the check**
     - **Given** `checklists/done-retro.md`
     - **When** a guard test reads it
     - **Then** it holds a line that says each retro follow-up is a `#id` or `none: <reason>` and names `scripts/check-retro-followups.py` as `Evidence:` (not `Gate:`, because mob-defaults' `loop_checklists.py` accepts only its own gate scripts), and the test fails when the line or the script name is missing.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`, including `kickoff_check.py` and `loop_checklists.py`; Dispatch has not cleared it for change); checking retros dated before 2026-11-27; wiring the check into `scripts/mob_process.py check` or the pre-commit hook (the facilitator runs it at the retro, next to `kickoff_check.py`; a wiring card can follow); whether a filed `#id` exists on the board (the board is not read here).
- **Done when:**

    python -m unittest tests.test_retro_followups_463
    python scripts/check-retro-followups.py
