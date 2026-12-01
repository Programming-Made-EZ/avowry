# Non-author review of ESUC Ready-check GREEN 0557acb

You are a read-only reviewer. Do not edit files, do not commit, do not push, do not start other seats. TRY TO BREAK the change. Reply with exactly one of:

- `SIGN-OFF` and any MINOR findings
- `CHANGES` and the blocking findings that must be fixed before the Ready check is trusted

Parent RED: 64c7247. GREEN under review: 0557acb (`Card 166 ESUC GREEN: Ready check refuses a missing Dimensions answer and a yes with no fix`). Author: grok facilitator ctx-fac-grok-20261130-2030. You are a different family.

## Owner ruling (2026-11-30 20:32 PT, applied)

Every story answers four Dimensions of Difficulty (Environment, Scope, Unknown, Communication) yes or no at refinement. A yes records its fix on the same line in a fixed form. The Ready check enforces this.

Fixed mitigations:

- Environment: `escalated to <who>`
- Scope: `split into #N, #M`
- Unknown: `spike #N`
- Communication: `synchronous: <who> joins <how>`

## What GREEN claims

- `scripts/check-story-persona.py` `check_dimensions` refuses a missing answer and a yes with no recorded mitigation.
- `scripts/board/new_card.py` `check_draft` requires the four lines on Story drafts.
- `scripts/board/CARD.template.md` carries the four-line ESUC field.
- `TEAM_WORKING_AGREEMENT.md` D258 names the Ready check and the 20:32 ruling.
- Tests: `tests/board/test_story_persona.py` (missing answer, yes with no fix, four nos pass) and `tests/board/test_board_newcard.py` (draft missing a dimensions answer; draft with a yes and no fix).

Evidence record: `.mob/records/166/esuc-green.md`. Command claimed: `python -m unittest tests.board.test_story_persona tests.board.test_board_newcard -v` — 30 tests, OK.

## Files to read

- `git show 0557acb` and `git show 64c7247` (RED)
- `scripts/check-story-persona.py`
- `scripts/board/new_card.py` (`check_draft`)
- `scripts/board/CARD.template.md`
- `TEAM_WORKING_AGREEMENT.md` (D258 / Dimensions of Difficulty paragraph)
- `tests/board/test_story_persona.py`
- `tests/board/test_board_newcard.py`
- `checklists/ready.md` (the Dimensions line)
- `board/166-move-the-generated-phrase-link-into-the-source-map-the-grammar-and-the-bench-scorer-follow.md` (card 166 now has four `no` answers)

## Attack list (not exhaustive)

Read the production code and the tests and try to make a bad card pass or a good card fail. In particular:

1. Does the Ready check that runs on the live board (`check_card` / archive) actually refuse a missing answer, or only `new_card.check_draft`?
2. Do Contract drafts get a Dimensions check?
3. A yes whose mitigation is the wrong form (for example `escalated to` missing, or `spike` without `#N`).
4. Duplicate dimension lines; extra text on a `no` line; bold vs plain field labels.
5. Tests that name a behaviour the code does not implement, or code paths with no test.
6. Does `required=False` let a refined-in-place story ship with no Dimensions lines?

You may run the unit tests read-only. Do not change the tree.

## Reply shape

First line: `SIGN-OFF` or `CHANGES`.

Then findings, each with: id, severity (BLOCKING / MINOR), the file and behaviour, and what would have to change. No process-rule coaching. This is a product Ready-check review.
