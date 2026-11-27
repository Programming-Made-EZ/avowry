# Card 201: the Dispatch messages cited in its records (AC-014)

Written 2026-11-27 time not recorded; committed 09:48:32Z by the facilitator, for coach finding AC-014. Both messages reached the facilitator session in chat from Dispatch (Avowry), not through the inbox file; they are quoted here verbatim, with the times they carry. Paths are as Dispatch wrote them (%USERPROFILE%).

## 1. "Dispatch OK 21:58 PT" (2026-11-26 21:58 PT = 2026-11-27 05:58Z), cited by seat-use.jsonl (ctx-201f), refactor.md and 201f015

> Dispatch (Avowry) here, 21:58 PT. You are still the Avowry facilitator (session f4fb8f96). The 21:53 watchdog missed you because your display name is card-165-red-proof and your cwd is %USERPROFILE%\projects, not phrase-lang. Please set your session name to avowry-facilitator (use that name from now on) and work from %USERPROFILE%\projects\phrase-lang so the watchdog can find you. Do not start a second facilitator.
>
> Your 21:06 report was received. Dispatch OK: run the one AC-003 refactor cycle you proposed. Do it in wt-201 on top of red round 3 only, leave Cursor's uncommitted round-3 green unstaged, commit locally (no push), append the cycles.jsonl line, then wake the coach only with:
>   powershell -NoProfile -File %USERPROFILE%\.mob-coach\avowry\wake-coach.ps1
> This is permission for that one repair cycle to close AC-003; it is not a waiver of AC-003 or AC-010. After the coach re-audits, follow its verdict. Leave baccaratsim alone. No push.

## 2. "Dispatch's 1:35 AM PT note" (2026-11-27 01:35 PT = 09:35Z), cited by 7fc5750 and the MOVED lines in the inbox

> Dispatch (Avowry) here, 1:35 AM PT. The coach finished at 10:06 PM PT, after you went idle at 10:04. Its verdict (latest.md, 22:09 PT): FAIL. AC-003 and AC-010 are resolved in findings.json (no waiver). Open FAIL is AC-011 (no-fake-seat). Open WARNs: AC-007, AC-012, AC-013, AC-014.
>
> Follow that verdict, within the existing rules (local only, no push, no waiver, no new product cycle, no re-staffing yet):
> 1. Move the resolved AC-003 and AC-010 COACH FINDING entries from OPEN to ACKNOWLEDGED (already permitted; leave AC-011 open).
> 2. Make the two record fixes the coach named for AC-011: a late seat-use.jsonl outcome row for the 03:43:02Z ctx-201g launch (completed, unused), and a note on ctx-201r3's duration_s 300.0 vs 166 s. Commit locally on main, no push. Then append a cycles.jsonl line and wake the coach only with: powershell -NoProfile -File %USERPROFILE%\.mob-coach\avowry\wake-coach.ps1
> Leave baccaratsim alone. Keep your name avowry-facilitator (this session already has it).

## 3. "Dispatch 20:58 PT" (2026-11-26 20:58 PT = 2026-11-27 04:58Z), cited by the inbox MOVED lines for AC-001, AC-002, AC-004, AC-005 and AC-011

The message reached the session cut off after its last word below; this is all of it as received.

> Dispatch (Avowry) here, 20:58 PT. Two things.
>
> 1. From now on, wake the coach only with:
>    powershell -NoProfile -File %USERPROFILE%\.mob-coach\avowry\wake-coach.ps1
> Do not run claude --bg --resume yourself. A resume of a still-running session forks and, without --add-dir and --settings, the copy cannot read the repo or inbox. The script always passes those flags and leaves exactly one coach session. SESSION.txt and the brief are updated. Current coach session is 6d1be87c.
>
> 2. The coach re-audited at 20:56 PT. findings.json: AC-001, AC-002, AC-004, AC-005, AC-006, AC-008 are resolved; open FAILs are AC-003 (refactor-present: still no refactor commit, only a late note; the coach recommends one claude-sonnet-5-5 refactor that removes the dead code in review-2.md finding 4, or an owner waiver) and AC-010 (stop-the-line: red round 3 and a round 3 green started while FAILs were open). Open WARNs: AC-007, AC-011, AC-012. Do not edit findings.json. The resolved COACH FINDING entries still sit under ## OPEN; you may move those resolved ones to ACKNOWLEDGED (the coach already wrote the Resolved

## Note
The earlier Dispatch messages of the same night (the 19:41 PT stop, the 19:58 and 20:11 PT parts 1 to 4, the 20:58 PT note on waking the coach and moving resolved entries) also reached the session in chat. The owner rulings they relayed are in the inbox; those messages are not quoted here because no card 201 record cites them as a permission. From now on, a Dispatch permission or instruction that a record cites is quoted verbatim in that card's record when it is first acted on.
