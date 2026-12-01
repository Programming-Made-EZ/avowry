# Facilitator handoff (grok one-shot, Dispatch 20:30 PT 2026-11-30)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-2030. Picker PICK grok.
- **Owner standing rules (live call 20:24-20:29 PT):** product only during sprints; process-change ideas wait for the retro; process work only if strictly required to unblock product already in flight, and then only that minimal unblock. Retros cover product, team, organization and individual; only product items go on the product board. ESUC Dimensions of Difficulty on every story: apply now, before further work on card 166.
- **Previous run:** ctx-fac-grok-20261130-1750 stopped by Dispatch at 20:28 PT. Outcome: stopped by Dispatch: owner product-only rule. Commits 5d8af61 and 2b1bcdf are on origin/main (2b1bcdf).
- **HEAD:** 2b1bcdf at pickup; this commit adds launch/outcome rows, parked-for-retro list, and status files. Coach at pickup: WARN, open-FAILs=none, AC-361 resolved, WARN AC-362.
- **Product next:** ESUC Ready-check (RED then GREEN) then card 166.

## Parked for the retrospective (do not work; do not open new process cards)

- Card 556 remaining D335 criterion 2/3 BLUE and related process repairs
- Card 551 trail with interrupts:536, ship, sign-off, retro
- Card 548 remaining D302 retro voices before GitHub Done
- Coach-ledger side fixes
- Muse coach FileNotFoundError follow-ups
- Open process coach findings (WARN AC-362 and other process findings/checklists)
- At the next retro: list process/tooling cards (556, 554, 553, 551, 550, 549, 548, 542, 541, 538, 534, 530, 527, 524, 523, 520, 515, 514, 468, 465, 440 and the rest), move each into the retro, take them off the board

## Pick up here

1. ESUC (owner 20:32, before card 166): RED tests that the Ready check refuses a missing Dimensions answer and a yes with no fix; GREEN the template field, Ready check, TWA if still owed; record card 166's four answers on the issue body; push each commit.
2. Card 166 product work, test-first, non-author review. Parts 1 and 3 exist on `card-166` (`wt-166`, ee5416d) and never reached main; part 2 (GRAMMAR.md / cheat sheet re-freeze and LLM check) is still owed. User-visible generator change needs a default-off feature flag (D136/D315).
3. A coach FAIL on product work stops the line. Process-rule coach findings go on the retro list.
4. After every commit: cycle line, then `wake-coach.ps1 -Wait`. Push through Git Bash `.mob/records/push/push_main.sh` after PASS/WARN with open-FAILs=none on product FAILs.
5. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach; never write the local account name.

## Rules

- Every commit goes through `git commit` and its hooks. No commit-tree, no `--no-verify`.
- Push every commit through Git Bash `.mob/records/push/push_main.sh`.
- One facilitator, one coach.
