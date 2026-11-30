# Facilitator handoff (grok one-shot, Dispatch 11:55 PT 2026-11-30)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-1155. Picker PICK grok with override exclusions claude (weekly limit until Dec 1 10 PM PT), qwen (D332 memory peak), agy (delete guard not enforced), codex (no write seats until card 305). Probe 2026-11-30T19:56:34Z; later probes 2026-11-30T20:37:33Z and 2026-11-30T21:05:03Z.
- **Muse 11:00:** outcome quota_exhausted 429, duration_s 1348, recorded in seat-use. Reset was 12:09 PT; Muse probe is OK again.
- **Card 548:** fallback coach works. latest.md names OpenAI Codex / gpt-5.6-sol (13:18 PT audit, last_audited_line 371). Non-author review ACCEPT: agy ctx-548q. Product-manager SIGN-OFF: qwen ctx-548pm, 203.8 s, `.mob/records/548/sign-off.md`. GitHub Status In Progress. **Not Done:** open FAILs AC-334, AC-335, AC-339, AC-340 (coach escalated to owner). AC-336/337/338/341 resolved. apply-no-rewind repair is on main (96834b6). Ancestor-order guard still owed (AC-339 / CC-006).
- **HEAD:** 70ca094 on origin/main (PM SIGN-OFF). This exit commit follows the 13:18 PT coach wake.
- **Coach:** fallback path is the live coach (Claude weekly-blocked). wake-coach.ps1 stops a blocked copy by id; brief is built from live state.json; apply refuses to rewind last_audited_line.
- **Inbox:** 25 open, 0 unparsed (two duplicate 12:18 AC-339/AC-340 entries flushed by fallback apply; PROGRESS marks them as duplicates of the canonical entries).

## Pick up here

1. Do not mark 548 Done while AC-339/334/335/340 are open. Remaining 548 item: ancestor-order guard (task-force record must be an ancestor of the first work commit; 323180f cannot be rewritten).
2. **Card 556** next work: D335 four picker seats (developer not facilitator), **one criterion per cycle**, launch rows committed before every seat (CC-003, CC-004, CC-007). BLUE-1 for criterion 1, then criterion 3 green. Non-author review of 92ed841 and d404789.
3. Then card 551 trail with `interrupts`:536, ship/signoff/retro.
4. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach; do not wait on Claude (weekly limit until Dec 1 10 PM PT).
5. After every commit: cycle line + `wake-coach.ps1 -Wait` (it will fallback).
