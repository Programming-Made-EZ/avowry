# Card 201 refactor steps (facilitator, 2026-11-27 time not recorded; committed 03:59:30Z)

No refactor step was taken after either committed green; each was followed directly by the next red. That breaks the agreement's rule (a refactor commit, or a recorded "no refactor needed because ...", after each green, before the next red or Done). The record below states what each refactor step should have recorded; it is written late, not at the time.

- After green d8f5e0b (round 1): a refactor WAS needed: the converter carried dead code (review.md finding 6: an unused had_trailing_nl and two branches computing the same thing). It was removed inside green round 2 (41e7220) under R201-1, not as its own refactor step.
- After green 41e7220 (round 2): a refactor IS still needed: two lines of new dead code (review-2.md finding 4, convert-holdout-to-avow.py about lines 124-125 and 128). No refactor step ran; red round 3 (9bee835) followed directly. The removal is the refactor step after the round 3 green, staffed to the 18:48 and 18:52 rulings, before any further red or Done. Correction (2026-11-27T11:04:32Z, review-3 finding 3): the removal actually ran as 201f015 between red round 3 (9bee835) and the green, while the round 3 tests were failing, on Dispatch's 21:58 PT OK (dispatch-permissions.md); the refactor step after the round 3 green is 3296d7f (ctx-201f2).

## Refactor step (ctx-201f, AC-003 repair)

Behaviour-preserving removal in scripts/convert-holdout-to-avow.py (worktree ~/projects/wt-201, branch card-201, from HEAD 9bee835), closing review-2.md finding 4. Nothing else changed: no test, no other file.

Removed (line numbers before the change):
- Lines 124-125: `if not lines and data:` / `lines = [data]`. Dead: `data.splitlines(keepends=True)` returns a non-empty list for any non-empty bytes, so `not lines and data` can never be true.
- Line 128: the `HEADING_PREFIX and` guard in `if HEADING_PREFIX and line.startswith(HEADING_PREFIX):`. Dead: HEADING_PREFIX is the constant `b"### start.phrase"` (line 12), always non-empty and truthy, so the guard never changes the result.

Not touched: the path_is_tracked git-error note in finding 4 (outside this step).

Before: `Ran 24 tests`, `FAILED (failures=2, skipped=1)` (both failures in test_heading_and_fence_end_anchored_and_lone_cr_closes, red round 3).
After: `Ran 24 tests`, `FAILED (failures=2, skipped=1)` (the same two failures, nothing new).
Command: python -m unittest tests.test_holdout_baseline_201 tests.test_make_holdout_tasks tests.test_no_holdout_in_tracked_files

## Refactor step after green round 3 (ctx-201f2)

Changed (scripts/convert-holdout-to-avow.py, worktree ~/projects/wt-201, branch card-201, base 3e885a3, uncommitted): HEADING_PHRASE is now built from HEADING_PREFIX with re.escape, so the text "### start.phrase" has one source. Behaviour-preserving; no test or other file touched.

Before: `Ran 24 tests in 9.716s`, `OK (skipped=1)`.
After: `Ran 24 tests in 9.212s`, `OK (skipped=1)`.
Command: python -m unittest tests.test_holdout_baseline_201 tests.test_make_holdout_tasks tests.test_no_holdout_in_tracked_files
Time of after-run record (date -u): Fri Nov 27 10:55:11 UTC 2026
