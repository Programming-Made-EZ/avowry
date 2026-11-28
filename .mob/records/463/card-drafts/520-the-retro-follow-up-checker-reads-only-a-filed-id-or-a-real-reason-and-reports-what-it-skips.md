# The retro follow-up checker accepts only a filed #id at the line's end or a real reason, and reports what it skips

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/check-retro-followups.py`, `tests/test_retro_followups_463.py` or a new test file)
- **Source:** card 463's QA review (.mob/records/463/review.md, findings 4 to 6 and revert rows N6 and S2) and its retro voices: a #id mentioned anywhere in a bullet passes (a prose "(#447 lists them) are still unfiled" exits 0); `none because ...` without the colon passes; a reason that only defers filing ("to be filed by facilitator during retro re-rank") passes; undated or non-card retros and a missing docs/retros folder are skipped silently; a missing or non-UTF-8 path gives a traceback; the section end rests only on the real retros.
- **Depends on:** 463
- **Story:** As Morgan, I want the retro checker to accept a follow-up only when it ends with the card that carries it or gives a real reason, and to say what it skipped, so that a retro that passes the check really has every follow-up filed or reasoned.
- **Consumer value:** A retro cannot pass with a follow-up that only mentions a card or promises to file one later, and a check that skipped a file says so.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] the outcome is at the end of the line**
     - **Given** retro fixtures whose follow-up lines end with ": #<digits>" or ": none: <reason>", one that only mentions a #id in the middle, one with "none because" and no colon, and one whose reason only defers filing ("to be filed", "will be filed", "later")
     - **When** the checker runs on them
     - **Then** the first two pass and each of the others exits 1 naming the file and line; card 201's and card 462's retros still pass (or the card records the one-line fix each needs).
  2. **Scenario: [E] what is skipped is reported**
     - **Given** a new retro with no Date: line and a file name that is not card-NNN-date, a `--root` folder with no docs/retros, and a path that does not exist or is not UTF-8
     - **When** the checker runs
     - **Then** each prints a `<file>: <reason>` line instead of skipping silently or printing a traceback, and the exit code says whether anything was checked.
  3. **Scenario: [B] the section end is pinned by a fixture**
     - **Given** a fixture with a bad bullet under the heading after the follow-up section
     - **When** the checker runs
     - **Then** that bullet is not read as a follow-up, and a test fails if the section is allowed to run on.
- **Not in this card:** checking that a #id exists on the board (it needs a network call); retros dated before 2026-11-27.
