# D310: card 466's retro: the task force stays, two follow-up cards are filed and placed, and the process pick

Proposer: the facilitator, synthesising the five retro voices of card 466 (.mob/records/466/retro-voices/: architect, product manager, test author, developer, QA reviewer; each in its own fresh context on its own probe, D302). Every role voted keep. The QA voice's prompt pointed it at the other voices and asked it to settle (the facilitator's error, coach WARN AC-123, claude-voice-prompts.md); its settlements are weighed here as one view.

This card's coach findings: FAIL AC-099 (the architect, red and green ran with no coach verdict between them; the per-line wake rule is now in cycle-start step 7), FAIL AC-106 with WARN AC-104 (slice Amendment 1's counts were wrong; the verdict on it was read only in part), WARNs AC-105 and AC-110 (step records uncommitted at their cycle line), AC-116 (a Next line for a step that did not wait) and AC-123 (the voice prompts).

## The proposal

1. Members: all five roles stay on the task force for the next similar checker card.
2. Follow-ups, filed with scripts/board/new_card.py --apply and placed by scripts/board/rerank.py after the last card D308 placed (#520), A then B:
   - A (.mob/records/466/card-drafts/A-...): tests pinning the checker's untested rules: the reuse of the older checker (M50), the template's evidence on checklist line 12 (M52: the architect, developer, test author and QA voices name it; it was the green's own regression and is held today only by an outside script), the bare D fallback (M09), a multi-line pick (M49) and a missing decision index (M28).
   - B (.mob/records/466/card-drafts/B-...): a committed refactor comparison script (the test author's and developer's voices, and card 463's).
   - No card: M12/M13, the word "counted" in a tally: none: criterion 1 defines the tally as "<n> of <m>" and a word rule would be a new rule for a Decider first (the architect voice asked for it, the QA voice against; the facilitator weighs the card's own Not-in-this-card line). M02/M03: none: no criterion covers the heading's case. architect.md section 6: none: green-record.md records the final line.
3. Process pick, four parts:
   (a) Outside checkers before red and green (the architect's and developer's picks, the shared root of the green's regression): when a design gives a checklist or other checked text, the facilitator runs the outside checker on it (loop_checklists.py for a checklist) before the red is seated, and the gate runs loop_checklists.py on the card's checklists with no new problem against the baseline.
   (b) The non-author review covers the refactor (the QA voice's pick): the QA revert table ends with a count line "covered by new tests: <ids>; guarded elsewhere: <ids> (by what); MINOR: <ids>", any slice amendment quotes that line word for word, and the QA seat re-runs the caught mutations on the refactor commit before the sign-off. The test author lists each boundary the design names before the red is committed (the test author's pick).
   (c) Into cycle-start step 7 and STARTUP.md section 7, from this card's coach findings: commit each step record before its cycle line; write a Next line only for a step that really waits; read the whole latest.md after every wake; a retro voice's prompt neither points it at other voices nor asks it to settle between them.
   (d) Dispatch's proposal of 2026-11-28 00:45 PT (classed under D299): a harness or system reminder is never answered as a turn's reply; after each records step the next step's tool call follows in the same turn.
   Expected outcome (D301): the next similar card's green adds no finding an outside checker would have shown, its slice needs no correction after an amendment, the refactor has a non-author check, and no coach WARN repeats one of this card's; observed in that card's green record, review.md and the coach's verdicts.

## Draft A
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

## Draft B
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

## Vote

Yes adopts the three parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
