<!-- QA reviewer retro voice: claude-opus-5-5, ctx-464rq (fresh, non-author). Time read from date -u when this was written: 2026-11-28T16:30:34Z (read at Sat Nov 28 16:30:34 UTC 2026). -->

# Card 464 retro: QA reviewer

## 1. What held and what failed

Held:
- The revert table before the refactor (D308) found real gaps. 73 mutants were run and 14 survived. Ten of those were gaps that tests could close, among them M10 and M12, where an unknown `merge-base` exit code made the checker exit 0. The card forbids that ("it never exits 0 when it cannot tell"). Shown in review.md, revert table and count line.
- The count line added up (10 + 0 + 4 = 14), and slice.md Amendment 1 quotes it word for word, so the asked-for tests were declared before they were written. Shown in slice.md Amendment 1 and review.md.
- B1 to B3 caught every mutation listed for them, and nothing else failed. Shown in red-record.md, "Boundary tests (ctx-464r2)".
- The re-run on the refactor commit 6e38f7f (D310 (b)) caught all 69 rows. No mutation stopped applying. M40 now reaches more lines, and the review says so. Shown in review.md, "Re-run on the refactor".
- The runtime GIT_TRACE test caught fetch and ls-remote calls that were spelled to slip past the source scan (M64, M65). The no-network criterion therefore holds at run time, not only as text. Shown in review.md, rows M63 to M67.

Failed:
- The red's D310 (b) boundary table followed the design, so it covered the design's five cannot-tell reasons and nothing more. The design never said what an unknown `merge-base` exit code does, and the green added a sixth reason that no test covered. The default-root test only showed that the root was not the temporary directory, so `parents[0]` and `parents[2]` both survived. Shown in architect.md section 2, red-record.md, and review.md rows M10 to M12, M18, M30, M56 and M57.
- The QA seat's outcome row was first logged from an interim notice (571.5 s instead of 945.6 s). Shown in slice.md Amendment 1, "Seat-row correction".
- review.md still starts with CHANGES. Only the facilitator note at its end says the verdict was resolved. Shown in review.md, last paragraph.
- Outside my seat, but it touched the push hold: AC-139, where a `git push origin main` ran by accident through an unquoted heredoc and the pre-push hook stopped it. Shown in ac-139-repair.md.

## 2. One process improvement

Before the red is seated, the architect lists every outcome of each external call the design makes: each exit code, plus "anything else". Examples are `merge-base` returning 0, 1 or something else, and `log` returning empty output or failing. The test author then maps each outcome to a test in the D310 (b) table.
- Outcome it should improve: QA should find untested branches at the design step, not at the first revert table. That would remove the extra test-author seat and the slice amendment that this card needed.
- How it would be observed: on the next checker card, the first count line's "covered by new tests" list holds behaviour that no design or slice record named, if it holds anything at all. No new cannot-tell reason or exit path first shows up in the green record.

## 3. Follow-ups

- M39: no test passes a relative path. The gate shows that no-argument mode prints absolute paths, which include the home folder. Print paths relative to `--root` and test it with a relative argument. Carried by: a new card.
- M05 and M25 (equivalent mutants). Carried by: none: no behaviour can differ.
- M23 (origin matched by substring). Carried by: none: the exit code stays safely 1.
- architect.md is out of date on the cannot-tell format and the sixth reason. Carried by: none: Note 1 and Amendment 1 supersede it.
- Seat outcome rows logged from an interim notice. Carried by: a new card (log a row only from the harness's completion notice).
- While the push hold stands, the gate accepts `retro-pushed rc=1` by reading it, so a new unpushed or cannot-tell line would look the same. Carried by: a new card (the gate compares the lines with the expected list).
- A review verdict line left at CHANGES after its asks are closed. Carried by: none: the facilitator note records the closure.

## 4. Keep or drop

Keep. The QA seat was the only one that ran the code against wrong versions of it. It found that the checker could exit 0 on a "cannot tell" outcome, which the card forbids, and the red's boundary list and the PM's read-only sign-off both missed it. The PM's sign-off says it could not see the tests run, and the QA re-run covers exactly that.
