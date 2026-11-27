# A retro's process improvement pick names a numbered Decider with a counted tally, or says none with a reason

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`checklists/done-retro.md`, `scripts/check-retro-pick.py`, its tests under `tests/`)
- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 6. Card 201's retro already writes "Adopted as Decider D296 (3 of 3 counted Yes)"; nothing checks that a pick is carried to a D### this way.
- **Depends on:** 463 (the retro section reader and the 2026-11-27 cutoff are reused from `scripts/check-retro-followups.py`)
- **Story:** As Morgan, I want each retro's "Process improvement pick" to name the Decider that adopted it and its counted tally, so that a process change is a numbered, reviewable decision and not a sentence in a retro.
- **Consumer value:** A pick that was never put to a Decider is found at the retro, before it is applied as if it were adopted.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] a pick with a Decider and a tally**
     - **Given** a retro dated 2026-11-27 or later whose "Process improvement pick" section says "Decider D296 (3 of 3 counted Yes)"
     - **When** `python scripts/check-retro-pick.py <retro>` runs
     - **Then** it exits 0; the same section with no `D<digits>`, with a `D<digits>` and no "<n> of <m>" tally, or with no section at all exits 1 naming the missing part.
  2. **Scenario: [B][E] none, and a Decider that does not exist**
     - **Given** a pick written as `none: <a reason of at least 3 words>`, a bare `none`, and a pick naming D999 where `docs/decisions/` has no D999
     - **When** the script runs on each
     - **Then** the reasoned none exits 0, the bare none exits 1, and the unknown Decider exits 1 naming D999 (the number is looked up in `docs/decisions/INDEX.md`).
  3. **Scenario: [M][I] older retros and the checklist line**
     - **Given** the `docs/retros/` folder and `checklists/done-retro.md`
     - **When** the script runs with no argument and a guard test reads the checklist
     - **Then** only retros dated 2026-11-27 or later are checked and the real folder exits 0; the checklist's "One Decider pick" item names `scripts/check-retro-pick.py` as `Evidence:` and the test fails without it.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`, including `kickoff_check.py` and `loop_checklists.py`; Dispatch has not cleared it for change); judging whether the tally is arithmetically right beyond "<n> of <m>" with n at most m; running a Decider.
- **Done when:**

    python -m unittest tests.test_retro_pick_466
    python scripts/check-retro-pick.py
