# Holdout task prompts say Avowry, not the old language, before any baseline 2 run

- **Status:** Ready
- **Shape:** Story
- **Type:** bug
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/make-holdout-tasks.py`, `tests/test_make_holdout_tasks.py`)
- **Source:** card 201 record `.mob/records/201/slice.md`, named limit of R201-1 ("before any baseline 2 run"): `PHRASE_WRAPPER_LINES` at `scripts/make-holdout-tasks.py:17` still writes the old-language prompt line into the generated prompts; `review-2.md` and `review-3.md` (section 4) confirm it is unchanged.
- **Depends on:** 201
- **Story:** As Dana, I want the generated holdout prompts to name Avowry and nothing else, so that a baseline 2 row measures a model writing avow from the Avowry documentation and not a model told to write the old language.
- **Consumer value:** A baseline 2 run is valid the first time it is run; a row produced with the old-language instruction would have to be discarded.
- **Acceptance criteria (at most 3, each failing on partial work; every input is a synthetic fake holdout):**
  1. **Scenario: [Z][O] the wrapper line names Avowry**
     - **Given** a synthetic write task and a synthetic modify task
     - **When** `make-holdout-tasks.py` builds the Avowry arm
     - **Then** the instruction line reads `Use the provided Avowry documentation. Return only valid Avowry source.`, the start fence stays the avowry fence, and a case-insensitive scan of every generated prompt for the old language name finds nothing outside the synthetic task text itself.
  2. **Scenario: [E] the task text that still names the old language is reported, as a count**
     - **Given** a synthetic task text that names the old language on two lines
     - **When** the builder runs
     - **Then** it prints `old-name-lines=2` (a count, never the lines) so the facilitator sees it before a baseline 2 run, and prints `old-name-lines=0` for a clean text.
  3. **Scenario: [I] the other arm and the stripping are unchanged**
     - **Given** the existing tests for the C# arm and `strip_language_wrapper`
     - **When** the card is done
     - **Then** the C# prompt is byte-identical to before, the strip function removes the new instruction line and the start block as it removed the old, and the test that asserted the old instruction line is updated to the new one.
- **Not in this card:** rewriting the holdout prose (it would change the hashed bytes, so it is the owner's call); renaming the arm's output folder.
- **Done when:**

    python -m unittest tests.test_make_holdout_tasks tests.test_holdout_baseline_201 tests.test_no_holdout_in_tracked_files
