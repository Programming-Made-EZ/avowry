# Facilitator handoff (grok one-shot, Dispatch 17:50 PT 2026-11-30, still in seat)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-1750. Picker PICK grok with override exclusions claude (weekly limit until Dec 1 10 PM PT), qwen (D332 memory peak), agy (delete guard not enforced), copilot (quota-reached), cursor (probe unavailable at pick time), codex (no write seats until card 305). Fresh pool probe 2026-12-01.jsonl after the 01:54:25Z verdict.
- **Card 548:** AC-339 resolved. Independent review ACCEPT (agy ctx-548q). PM SIGN-OFF (qwen ctx-548pm). AC-348 and AC-349 resolved by the coach 18:10 PT on 492ad95. GitHub Status In Progress. Retro voices (D302) still owed before Done.
- **Card 556:** AC-334/335/340/342/343/344/345/346/347 resolved. GREEN 1035872 and no-refactor 714f770 on origin/main. FIX-3 (criterion 3) closed. BLUE-1 for criterion 1 is next through D335.
- **HEAD:** 492ad95 on origin/main. Coach: fallback cursor (default) at 02:10:00Z, last_audited_line 392. Latest printed verdict: `COACH VERDICT WARN fac-1750-ac349 open-FAILs=none`.
- **Open FAILs:** none. Open WARNs: AC-350 (status-files; this refresh), AC-351 (red-before-green; post-hoc RED recorded). Owner ruling: the mob fixes root causes; do not wait on the owner.

## Pick up here

1. **Card 556 BLUE-1** through D335 (four picker seats, developer is not the grok facilitator, criterion 1 only, launch rows committed before every seat, fresh probe after the next wake verdict).
2. Card 548 GitHub stays In Progress until retro voices (D302). Do not mark Done while a FAIL is open.
3. Then card 551 trail with `interrupts`:536, ship/signoff/retro.
4. After every commit: cycle line, then `wake-coach.ps1 -Wait`, then push. Do not edit files during an in-flight wake.
5. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach. Nested grok in the same cwd collides with this session's leader socket; isolate with `--cwd` of a linked worktree. `muse_write` needs a clean linked worktree (`--disable-sandbox`).
6. `wt-556-fix3` is still linked and dirty (`scripts/mob_process.py` staged there); remove later with `git worktree remove` (not a recursive delete), not `--force` until the staged file is recovered or discarded on purpose.
