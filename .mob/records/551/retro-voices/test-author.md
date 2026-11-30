<!-- Card 551 retro voice, test-author: saved by the facilitator from the seat's reply, read-only in the repository (prompt .mob/records/551/prompt-551-voice.md) -->
<!-- grok grok-4.6, ctx-551rv-grok -->

The behavioural red held: `red-record.md` (3307ae1) drives `run_check` and FAILs criteria 1 and 2 on 367aaf3 (limit 517 against 536 and 598/599) while criterion 3 PASSes, then all three pass on main. The non-author review held (`review.md` ACCEPT) and PM signed the same table (`pm-signoff.md`). The first test did not: `test-runs-ac332.md` shows the helper file ERRORing on 367aaf3 (`retro_cards_audit_maximum` missing), so it never showed today's defect. The green seat reviewed itself (`review-facilitator.md`). Kickoff and slice were written after 2af2153 (`task-force.md`, `slice.md`). D332 never counted (`d332-run-voided.md`).

On the next stop-the-line repair, take a public-check red that FAILs a named criterion on the pre-fix SHA, then green. Outcome: the card's first test file is a real red. Observed: that card's `red-record.md` shows assertion FAILs on today's check in a commit before the fix.

- Helper unit test still names the new function: none: the behavioural file already pins the three criteria.
- Author-written review file in the trail: none: it is labelled as the author's own check.
- Retroactive kickoff and slice: none: both records already say they were written after the fix.
- Memory-voided D332: none: the run is recorded as not a decision.

Keep the test-author seat on a repair card: this seat is what put AC-332 onto today's `run_check` with FAILs on 367aaf3.
