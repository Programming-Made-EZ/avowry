# Facilitator handoff (grok one-shot, Dispatch 11:55 PT 2026-11-30)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-1155. Picker PICK grok with override exclusions claude (weekly limit until Dec 1 10 PM PT), qwen (D332 memory peak), agy (delete guard not enforced), codex (no write seats until card 305). Probe 2026-11-30T19:56:34Z; later probe 2026-11-30T20:37:33Z.
- **Muse 11:00:** outcome quota_exhausted 429, duration_s 1348, recorded in seat-use. Reset was 12:09 PT; Muse probe is OK again.
- **Card 548:** fallback coach works. latest.md names OpenAI Codex / gpt-5.6-sol (12:36 PT audit, last_audited_line 367; restored after the 12:51 PT last-match rewind). Non-author review ACCEPT: agy ctx-548q, 308.6 s, `.mob/records/548/review.md`. GitHub Status In Progress. **Not Done:** open FAILs AC-334, AC-335, AC-339, AC-340. AC-336/337/338 resolved by the coach. Ancestor-order guard and PM sign-off still owed (AC-339 / CC-006). apply-no-rewind repair: extract ranks by last_audited_line, apply refuses rewind, brief is built from live state.json.
- **HEAD:** e136093 on origin/main at the review ACCEPT; this commit is the apply-no-rewind repair. Cycle 368 (548-review) is still unaudited.
- **Coach:** fallback path is the live coach (Claude weekly-blocked). wake-coach.ps1 stops a blocked copy by id, Push-Locations the repo, and passes --repo into the Codex adapter.
- **Inbox:** 23 open, 0 unparsed. AC-339 CC-006 and AC-340 CC-007 flushed from the 12:18 audit.

## Pick up here

1. Do not mark 548 Done while AC-339/334/335/340 are open. Next 548 items: ancestor-order guard (task-force record must be an ancestor of the first work commit), product-manager sign-off, then coach re-check.
2. **Card 556** next work: D335 four picker seats (developer not facilitator), **one criterion per cycle**, launch rows committed before every seat (CC-003, CC-004, CC-007). BLUE-1 for criterion 1, then criterion 3 green. Non-author review of 92ed841 and d404789.
3. Then card 551 trail with `interrupts`:536, ship/signoff/retro.
4. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach; do not wait on Claude (weekly limit until Dec 1 10 PM PT).
5. After every commit: cycle line + `wake-coach.ps1 -Wait` (it will fallback).
