# Facilitator handoff (grok one-shot, Dispatch 17:50 PT 2026-11-30, still in seat)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-1750. Picker PICK grok. BLUE-1 launch rows on `2cf84c7` (PICK copilot / PICK grok,codex,cursor); no BLUE-1 process has started.
- **Card 548:** AC-339, AC-348, AC-349, AC-352 resolved. Independent review ACCEPT (agy ctx-548q). PM SIGN-OFF (qwen ctx-548pm). GitHub Status In Progress. Retro voices (D302) still owed before Done.
- **Card 556:** FIX-3 closed. BLUE-1 launch rows committed; AC-354 RED `1adb335` GREEN `044ad30`. Seats wait for open-FAILs=none, then a fresh probe, then `check-seat-started-after-launch-commit.py` before each start.
- **HEAD:** 044ad30 (unpushed: 1adb335, 044ad30, this records commit). origin/main `2cf84c7`. Coach: last_audited_line 400. Latest printed verdict: `COACH VERDICT FAIL fac-1750-ac354-green open-FAILs=AC-355,AC-356`.
- **Open FAILs at write time:** AC-355 (push after FAIL; root-cause note in this commit), AC-356 (GREEN proof; `ac-354-green.md` in this commit). Do not push until the next wake prints open-FAILs=none.
- Owner ruling: the mob fixes root causes; do not wait on the owner.

## Pick up here

1. After this records commit's wake: if open-FAILs=none, push the unpushed stack, take a fresh probe, then start 556 BLUE-1 seats (copilot driver, grok navigator, codex QA, cursor PM). Run `check-seat-launch.py` and `check-seat-started-after-launch-commit.py` before each process.
2. Card 548 GitHub stays In Progress until retro voices (D302).
3. Then card 551 trail with `interrupts`:536, ship/signoff/retro.
4. After every commit: cycle line, then `wake-coach.ps1 -Wait`. Push only after PASS/WARN with open-FAILs=none. Do not edit files during an in-flight wake.
5. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach. Nested grok isolate with `--cwd` of a linked worktree.
6. `wt-556-fix3` is still linked and dirty; remove later with `git worktree remove` (not a recursive delete).
