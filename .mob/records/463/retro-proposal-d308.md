# D308: card 463's retro: the task force stays, one follow-up card is filed and placed, and the process pick

Proposer: the facilitator, synthesising the five retro voices of card 463 (.mob/records/463/retro-voices/: architect, test author, developer, QA reviewer, product manager; each written in its own fresh context, D302). Every role voted keep.

The idle stop (coach AC-087): after the green records commit and the coach's PASS at 07:57Z the facilitator's turn ended with no next step started; the refactor was ready and nothing waited on the owner, so the line sat about 50 minutes until Dispatch woke a new session. Root cause: D305 and D307 say to continue in the same turn, but no step record names its next step, so the end of a turn after a commit looked like a finished unit of work.

## The proposal

1. Members: all five roles (architect, test author, developer, QA reviewer, product manager) stay on the task force for the next similar checker card; none is dropped.
2. Follow-up: file draft 520 (.mob/records/463/card-drafts/; the checker accepts only a filed #id at the line's end or a real reason, refuses a deferring reason and a missing colon, reports what it skips, and pins the section end) with scripts/board/new_card.py --apply, and place it with scripts/board/rerank.py right after card 515. The other follow-ups the voices named are inside card 520, or need no card: none: the refactor's old-versus-new comparison stays a seat's recorded step, and sharing the retro() fixture helper waits until a second test file needs it.
3. Process pick, two parts: (a) from the QA reviewer's voice: the QA revert table runs on the green commit before the refactor seat starts, and any boundary tests it asks for go to the test author before the refactor; (b) from the developer's voice, answering the idle stop: every step record (red, green, refactor, review, sign-off, gate) ends with a line "Next: <step>, started by <role or the facilitator>", and the facilitator starts that step in the same turn as the record's commit (D305, D307). Expected outcome (D301): no test is added after the refactor it should have guarded, and no idle gap follows a step record; observed at the next card (its review range ends at the green, and each record's Next line is followed by that step's first command within minutes).

## Draft 520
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

## Vote

Yes adopts the three parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
