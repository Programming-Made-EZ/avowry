# The holdout converter's end-of-file and lone-CR cases are pinned by tests, and an indented or longer closing fence closes the fence

- **Status:** Ready
- **Shape:** Story
- **Type:** bug
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/convert-holdout-to-avow.py`, `tests/test_holdout_baseline_201.py`)
- **Source:** card 201 record `.mob/records/201/review-3.md`, findings 1 (test gap: two mutants pass all 16 subtests) and 2 (an older gap: the closing fence); `.mob/records/201/follow-ups.md`; the scope window in `slice.md` sends both to a follow-up card.
- **Depends on:** 201
- **Story:** As Morgan, I want the converter's line-end rules pinned by tests and its fence close to follow the CommonMark rule, so that a later edit of the converter cannot quietly stop converting a heading at the end of a file or start rewriting prose after an indented closing fence.
- **Consumer value:** Baseline 2 stays reproducible: the converter that produced the recorded hashes can be changed only with a failing test to say so.
- **Acceptance criteria (at most 3, each failing on partial work; every input is synthetic, never a real holdout):**
  1. **Scenario: [Z][B] the end of the data is a line end**
     - **Given** synthetic text whose last bytes are the old heading, and another whose last bytes are the old fence marker, each once with no newline and once ending in a lone CR
     - **When** `convert_bytes` runs
     - **Then** each is converted and the other bytes are kept; and each of the two mutants (`LINE_END` without `|\Z`, and without `|\r`) fails a named subtest.
  2. **Scenario: [E][M] a closing fence closes**
     - **Given** a synthetic fenced block closed by a line of one to three spaces then three backticks, another closed by four backticks, and after each a column-0 prose line that starts with the old declaration keyword
     - **When** the text is converted
     - **Then** the declaration inside the fence is converted and the prose line after the close is unchanged; a line of four spaces then backticks (indented code) and a line of two backticks do not close the fence.
  3. **Scenario: [I] nothing recorded moves**
     - **Given** the 16 existing subtests and the opt-in local check of the private copies (run by the facilitator with the opt-in variable set)
     - **When** the card is done
     - **Then** the 16 subtests pass unchanged, and the check reports the recorded counts (3 declarations, 1 heading, 1 fence) and every baseline 2 hash unchanged.
- **Not in this card:** the refusal rules (card 449), the prompt line (card 450).
- **Done when:**

    python -m unittest tests.test_holdout_baseline_201 tests.test_make_holdout_tasks tests.test_no_holdout_in_tracked_files
