# Facilitator handoff (grok one-shot, Dispatch 17:50 PT 2026-11-30, still in seat)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-1750. Picker PICK grok. Fresh pool probe 2026-12-01.jsonl after the 01:54:25Z verdict.
- **Card 548:** AC-339, AC-348, AC-349, AC-352 resolved. Independent review ACCEPT (agy ctx-548q). PM SIGN-OFF (qwen ctx-548pm). GitHub Status In Progress. Retro voices (D302) still owed before Done.
- **Card 556:** FIX-3 (criterion 3) closed. BLUE-1 for criterion 1 is next through D335 (developer is not the grok facilitator).
- **HEAD:** 4786ca3 (unpushed stack from 492ad95: 04b0943, 7f2bed0, f49f345, 4786ca3). Coach: fallback Codex / gpt-5.6-sol at 02:32:01Z, last_audited_line 396. Latest printed verdict: `COACH VERDICT WARN fac-1750-ac352-green open-FAILs=none`.
- **Open FAILs:** none. Open WARN: AC-353 (status-files; this refresh). Muse coach now starts via muse.cmd (AC-349 live); a 429 JSON echo is not a verdict and the next LRU coach is tried (AC-352 live: Muse failed 5.4s, Codex succeeded).
- Owner ruling: the mob fixes root causes; do not wait on the owner.

## Pick up here

1. After this records commit's wake and push: **Card 556 BLUE-1** through D335 (four picker seats, developer is not the grok facilitator, criterion 1 only, launch rows committed before every seat, fresh probe after that verdict).
2. Card 548 GitHub stays In Progress until retro voices (D302).
3. Then card 551 trail with `interrupts`:536, ship/signoff/retro.
4. After every commit: cycle line, then `wake-coach.ps1 -Wait`, then push. Do not edit files during an in-flight wake.
5. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach. Nested grok isolate with `--cwd` of a linked worktree. `muse_write` needs a clean linked worktree (`--disable-sandbox`).
6. `wt-556-fix3` is still linked and dirty; remove later with `git worktree remove` (not a recursive delete).
