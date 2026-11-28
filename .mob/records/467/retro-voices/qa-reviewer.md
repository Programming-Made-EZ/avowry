<!-- QA reviewer retro voice: claude-opus-5-5, ctx-467rq, fresh; time read from `date -u`: 2026-11-28T21:31:41Z (when it was read, before this file was written) -->

# Card 467 retro: QA reviewer

## 1. What held and what failed

Held:
- The revert table on the green, before the refactor (D308, D310), did its job. 21 of 52 mutations passed all (review.md, revert table). The count line sent 8 of them to boundary tests B1 to B6, and every B test caught each mutation named for it (red-record.md, "Boundary tests (ctx-467r2)").
- The QA probes showed that three of the six "unreachable" other-exit rows (log for a retro, status, log for a note) can be reached with a real git: a damaged index and a removed tree object. That proved the red and green records wrong on those rows, and B3 to B5 now test them (review.md, "The six other-exit rows").
- The re-run on the refactor 05938a4 caught 39 of 39 rows, so the refactor kept every caught behaviour (review.md, "Re-run on the refactor").
- The re-check of the narrowed guard found two false alarms, R15 and R18, caused by the absolute index 27. That led to the position fix c91e0f8, and the check of the fix (22 rows, R15 and R18 now pass, 17 intended catches) settled it (review.md, the two runbook sections).

Failed:
- QA missed the over-wide runbook pin at the green. R01 to R04 mutated only the bullet, with no row for a line changed outside section 5. A clean merge of an unrelated section 7 line broke the guard first (merge-finding.md), and the absolute index 27 needed a second QA pass to find.
- QA's totals line mixed the Q rows (script) and the R rows (runbook). The coach's correction (AC-184) and then the facilitator's correction of that correction followed: three edits for one count (review.md, the two Correction sections).
- QA's own AC-139 slips touched only scratch files: `tee -a` in round 1, plus sed and a python one-liner in the first review. It also ran on unmutated copies after refused edits, and the run was discarded before counting (review.md, the AC-139 paragraph and "Slip, corrected").

## 2. One process improvement

For any guard test that pins lines of a shared file (a runbook, a checklist), the QA revert table includes scope-edge rows from the start: a line added, deleted and edited just above and just below the card's scope window, and each must pass all.
- Outcome it should improve: an over-wide or position-fragile guard gets found at the QA review of the green, not by a merge from main or a second QA pass.
- How it would be observed: the next such card's review.md holds scope-edge rows in its first table, and that card has no merge-finding or narrowing commit for a guard test after the sign-off.

## 3. Follow-ups

- Pin Q05 (`--repo <subfolder>`), Q33 (relative `--repo` named as given), and Q41 and Q46 (the `*.md` and files-only filters) with tests: a new card.
- Q02, Q03, Q13, Q14, Q26 and Q27 (the rev-parse other-exit row and the merge-base error rows): none: not reachable portably with git.
- Q28 and Q42 (which older note is named, scan order): none: the order is arbitrary by design.
- Q23 (the redundant same-commit shortcut): none: equivalent mutant, harmless as written.
- The real-repository check takes about 40 s at every kickoff because it makes one git call per file (green-record.md): a new card, to cut the number of git calls.
- QA revert-table totals give one count per id prefix (Q, R, B) and add them up: a new card (QA checklist item).
- The sign-off names the pre-rename guard test: none: the facilitator note records the rename.
- The gate's 15 older Python failures: none: already carried by card 447.

## 4. Keep or drop

Keep. The QA seat found the 21 surviving mutations, the three reachable rows the authors had ruled out, and the two false alarms in the guard. No other seat produced any of these. Its miss of the wide pin is a gap in the table's rows, and the improvement above fixes that without changing the seat.
