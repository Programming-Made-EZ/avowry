# Facilitator handoff (grok one-shot, Dispatch 13:50 PT 2026-11-30, exiting)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-1350. Picker PICK grok with override exclusions claude (weekly limit until Dec 1 10 PM PT), qwen (D332 memory peak), agy (delete guard not enforced), copilot (quota-reached), cursor (probe unavailable at launch), codex (no write seats until card 305). Probe 2026-11-30T21:05:03Z. Outcome success at 2026-12-01T00:36:35Z, duration_s 9931.0.
- **Card 548:** AC-339 resolved (coach 14:12 PT, 135b864). Independent review ACCEPT (agy ctx-548q). PM SIGN-OFF (qwen ctx-548pm). GitHub Status In Progress. Retro voices (D302) still owed before Done.
- **Card 556:** AC-334/335/340/342/343/344/345/346/347 resolved. GREEN 1035872 and no-refactor 714f770 are on origin/main (714f770 push rc 0 00:31:44Z-00:33:17Z after the 16:30 PT PASS). Live wake-message reports HEAD and origin/main separately. BLUE-1 was not started in this dying one-shot.
- **HEAD:** 714f770 on origin/main at this parent. Coach: OpenAI Codex / gpt-5.6-sol, last_audited_line 389 at 2026-12-01T00:30:50Z. Latest printed verdict: `COACH VERDICT PASS 556-ac346-norefactor open-FAILs=none`.
- **Open FAILs:** none. Owner ruling: the mob fixes root causes; do not wait on the owner.

## Pick up here

1. **Card 556 BLUE-1** through D335 (four picker seats, developer is not the grok facilitator, criterion 1 only, launch rows committed before every seat, fresh probe after this verdict).
2. Card 548 GitHub stays In Progress until retro voices (D302). Do not mark Done while a FAIL is open.
3. Then card 551 trail with `interrupts`:536, ship/signoff/retro.
4. After every commit: cycle line, then `wake-coach.ps1 -Wait`, then push. Do not edit files during an in-flight wake.
5. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach. Nested grok in the same cwd collides with this session's leader socket; isolate with `--cwd` of a linked worktree. `muse_write` needs a clean linked worktree (`--disable-sandbox`).
6. `wt-556-fix3` is still linked and dirty (`scripts/mob_process.py` staged there); remove later with `git worktree remove` (not a recursive delete), not `--force` until the staged file is recovered or discarded on purpose.
