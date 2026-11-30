# Facilitator handoff note (D327; written 2026-11-30T01:02:09Z from date -u)

- Card: #536 (the pre-push check in one git pass). Gate GREEN, main fast-forwarded to b1281ef, gate record 2028144; the first push after it took 59 s (D320 met). Remaining: the retro (five voices, a D-vote on its pick, follow-up cards), then Done.
- Decisions today: D322 (least-recently-used seats; picker .mob/records/process/seat-picker/lru_pick.py), D327 (coach wakes per feedback loop, claude last in the picker, this note). Not yet voted: D324, D325, D326 (the owner's 15:14 PT proposal, by part).
- Open coach findings: none at this note. Open inbox: the 15:14 PT owner proposal; older coach-finding entries as inbox_open.py lists them.
- Push state: main pushed; push with .mob/records/push/push_main.sh after every commit (about 60 s).
- Next step and its commands: D324 to D326 one at a time (proposals in .mob/records/process/owner-2026-11-28/; voters from the picker; commit the picker output, wake the coach, then vote with nothing committed while it runs), then card 536's retro.
- Rules to keep: wake the coach only with wake-coach.ps1 -Wait and read the whole latest.md; a coach FAIL stops the line; no personal names or home paths in tracked text; no Co-Authored-By trailer; never stage .mob/records/probes/muse-reset-2026-11-16.jsonl.
