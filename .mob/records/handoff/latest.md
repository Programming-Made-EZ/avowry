# Facilitator handoff (grok one-shot, Dispatch 17:50 PT 2026-11-30, still in seat)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-1750. Picker PICK grok.
- **Card 548:** AC-339, AC-348, AC-349, AC-352 resolved. Independent review ACCEPT (agy ctx-548q). PM SIGN-OFF (qwen ctx-548pm). GitHub Status In Progress. Retro voices (D302) still owed before Done. Do not close on GitHub until those voices exist.
- **Card 556:** FIX-3 closed. BLUE-1b closed (criterion 1 replacement for AC-358/CC-016): PICK copilot / PICK grok,codex,cursor; probe 2026-12-01T03:45:14Z under `.mob/records/probes/`; launch rows `ctx-556-BLUE-1b-*` in 19a2209 before process start; Live-review QA ACCEPT and product manager ACCEPT; 94 tests OK in 130.518s. AC-357 GREEN `scripts/check-coach-ledger.py` in 19a2209; live salvage of the coach ledger (355+ rows, pending `[]`).
- **HEAD:** 0f92956. origin/main `8eb592e` until this handoff's MOB.md commit is pushed. Last coach: cycle 406 `COACH VERDICT WARN fac-1750-ac357-green,556-blue1b open-FAILs=none`. Open WARNs: AC-360 (stale MOB/handoff — this refresh), AC-361 (one-writer inventory).
- Owner ruling: the mob fixes root causes; do not wait on the owner.

## Pick up here

1. Push `2ec8469..` through Git Bash `.mob/records/push/push_main.sh` after this MOB.md/handoff commit's cycle+wake if open-FAILs=none.
2. Remaining D335: criterion 2 BLUE if still owed; criterion 3 BLUE (RED-3/FIX-3 exist). Four seats, developer is not the facilitator, one criterion, launch rows committed before each seat, non-author review.
3. Card 548 GitHub stays In Progress until D302 retro voices.
4. Then card 551 trail with `interrupts`:536, ship/signoff/retro.
5. After every commit: cycle line, then `wake-coach.ps1 -Wait`. Push only after PASS/WARN with open-FAILs=none.
6. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach.
7. `wt-556-fix3` and `wt-556-blue1` are linked; remove later with `git worktree remove` (not a recursive delete).
