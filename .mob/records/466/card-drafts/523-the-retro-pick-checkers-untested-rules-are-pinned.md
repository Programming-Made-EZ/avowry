# The retro pick checker's untested rules are pinned: the reuse of the older checker, the template's evidence, the bare D fallback, a multi-line pick and a missing decision index

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/check-retro-pick.py`, `tests/test_retro_pick_466.py` or a new test file)
- **Source:** card 466's QA review (.mob/records/466/review.md, MINOR findings M09, M28, M49, M50, M52), its acceptance sign-off's named limits and its retro voices (D310): nothing fails if the script inlines its own copy of the older checker's date and none rules (M50); if checklist line 12 loses "the tally in the retro" (M52, held today only by mob-defaults' loop_checklists.py, which the gate did not run); if a bare "Picked D296 (3 of 3 counted Yes)" stops being accepted (M09); if a failing multi-line pick reports the wrong line (M49); or if a missing docs/decisions/INDEX.md is reported as every Decider "not found" instead of naming the missing index (M28).
- **Depends on:** 466
- **Story:** As Morgan, I want each rule the retro pick checker relies on to be held by a test in this repository, so that a later change that drops one is caught here and not only by an outside script or not at all.
- **Consumer value:** A refactor of the checker or an edit of the checklist cannot silently remove a rule the retro check depends on.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [I] the reuse and the template's evidence are held**
     - **Given** the script and checklists/done-retro.md
     - **When** the tests run
     - **Then** a test fails if check-retro-pick.py stops importing CUTOFF_DATE, retro_date and REASONED_NONE from scripts/check-retro-followups.py, and a test fails if line 12 of done-retro.md no longer holds both `scripts/check-retro-pick.py` and "the tally in the retro".
  2. **Scenario: [B] the bare D fallback and a multi-line pick**
     - **Given** a fixture whose pick says "Picked D296 (3 of 3 counted Yes).", and a failing pick whose D number sits on the section's second line
     - **When** the checker runs
     - **Then** the first exits 0, and the second's error line names the line that holds its D number.
  3. **Scenario: [E] a missing decision index is named**
     - **Given** a `--root` with docs/retros but no docs/decisions/INDEX.md
     - **When** the checker runs
     - **Then** it prints one `<root>/docs/decisions/INDEX.md: missing` line and exits 1, instead of one "not found" line per Decider.
- **Not in this card:** requiring the literal word "counted" in the tally (M12/M13; D310 keeps the tally as "<n> of <m>"); the heading's case and trailing-space handling (M02/M03, no criterion); changing mob-defaults.
