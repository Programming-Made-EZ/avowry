# Facilitator handoff (grok one-shot, Dispatch 13:50 PT 2026-11-30)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-1350. Picker PICK grok with override exclusions claude (weekly limit until Dec 1 10 PM PT), qwen (D332 memory peak), agy (delete guard not enforced), copilot (quota-reached), cursor (probe unavailable at launch), codex (no write seats until card 305). Probe 2026-11-30T21:05:03Z.
- **Card 548:** AC-339 resolved (coach 14:12 PT, 135b864). Independent review ACCEPT (agy ctx-548q). PM SIGN-OFF (qwen ctx-548pm). GitHub Status In Progress. Retro voices (D302) still owed before Done.
- **Card 556:** AC-334/335/340 resolved (coach 15:21 PT). AC-342 resolved (coach 15:42 PT). AC-343/344/345 resolved (coach 16:09 PT). Open FAIL: AC-346 / CC-012. RED 95a6a17; this GREEN reads HEAD and origin/main separately.
- **HEAD:** 95a6a17 on origin/main at GREEN parent. Coach: OpenAI Codex / gpt-5.6-sol, last_audited_line 387 at 2026-12-01T00:16:26Z.
- **Open FAILs:** AC-346 (wake brief claimed HEAD equals origin/main from one ref). Owner ruling: the mob fixes root causes; do not wait on the owner.
- **Inbox:** AC-345 filed; AC-343/344/345 resolution lines owed from the 16:09 PT audit; AC-346 FAIL filed from 16:16 PT.

## Pick up here

1. After this GREEN's verdict: no-refactor of the brief change, then continue. After every commit: cycle line, then `wake-coach.ps1 -Wait`, then push. Do not edit files during an in-flight wake.
2. Card 548 GitHub stays In Progress until retro voices. Do not mark Done while a FAIL is open.
3. **Card 556 BLUE-1** after AC-346 clears: D335 four picker seats, developer is not the grok facilitator, criterion 1 only, launch rows committed before every seat. Fresh probe after the clearing verdict.
4. Then card 551 trail with `interrupts`:536, ship/signoff/retro.
5. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach. Nested grok in the same cwd collides with this session's leader socket; isolate with `--cwd` of a linked worktree. `muse_write` needs a clean linked worktree (`--disable-sandbox`).
6. `wt-556-fix3` is still linked and dirty (`scripts/mob_process.py` staged there); remove later with `git worktree remove` (not a recursive delete), not `--force` until the staged file is recovered or discarded on purpose.
