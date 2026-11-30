# Facilitator handoff (grok one-shot, Dispatch 13:50 PT 2026-11-30)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-1350. Picker PICK grok with override exclusions claude (weekly limit until Dec 1 10 PM PT), qwen (D332 memory peak), agy (delete guard not enforced), copilot (quota-reached), cursor (probe unavailable at launch), codex (no write seats until card 305). Probe 2026-11-30T21:05:03Z.
- **Card 548:** AC-339 resolved by the fallback coach 14:12 PT (line 375) at 135b864. Guard: `scripts/check-task-force-ancestor.py`; exception JSON limited to 548/323180f; index check never consults it. Independent review ACCEPT (agy ctx-548q, e136093). Product-manager SIGN-OFF (qwen ctx-548pm, 70ca094). GitHub Status In Progress. Retro voices (D302) still owed before Done. No extra refactor (see `.mob/records/548/ancestor-order-norefactor.md`).
- **HEAD:** 135b864 on origin/main (AC-339 GREEN, push rc 0). Coach: OpenAI Codex / gpt-5.6-sol, last_audited_line 375.
- **Open FAILs:** AC-334, AC-335, AC-340 (card 556). AC-341 WARN (status files). Owner ruling: the mob fixes root causes; do not wait on the owner.
- **Inbox:** 25 open, 0 unparsed.

## Pick up here

1. Card 548 GitHub stays In Progress until retro voices. Do not mark Done while AC-334/335/340 are open.
2. **Card 556** next: D335 four picker seats (developer is not the facilitator), **one criterion per cycle**, launch rows committed before every seat (CC-003, CC-004, CC-007). Fresh probe after the latest coach verdict, then non-author review of 92ed841 and d404789, then BLUE-1 for criterion 1, then criterion 3 through D335.
3. Then card 551 trail with `interrupts`:536, ship/signoff/retro.
4. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach; do not wait on Claude (weekly limit until Dec 1 10 PM PT).
5. After every commit: cycle line + `wake-coach.ps1 -Wait` (it will fallback).
