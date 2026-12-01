# Facilitator handoff (grok one-shot, Dispatch 20:30 PT 2026-11-30)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-2030. Picker PICK grok.
- **Owner standing rules (live call 20:24-20:29 PT):** product only during sprints; process-change ideas wait for the retro; process work only if strictly required to unblock product already in flight, and then only that minimal unblock. Retros cover product, team, organization and individual; only product items go on the product board. ESUC Dimensions of Difficulty on every story: apply now, before further work on card 166.
- **Previous run:** ctx-fac-grok-20261130-1750 stopped by Dispatch at 20:28 PT. Outcome: stopped by Dispatch: owner product-only rule. Commits 5d8af61 and 2b1bcdf on origin.
- **HEAD at this handoff:** 0557acb on origin (ESUC GREEN) plus the following 166-answers/archive commit. Launch 70718e0 on origin.
- **Product next:** card 166 (In Progress). ESUC is on origin. Land parts 1 and 3 from `card-166` / `wt-166` at ee5416d onto current main, test-first, default-off flag, non-author review. Part 2 (GRAMMAR.md / cheat sheet re-freeze and LLM check) still owed.

## Parked for the retrospective (do not work; do not open new process cards)

- Card 556 remaining D335 criterion 2/3 BLUE and related process repairs
- Card 551 trail with interrupts:536, ship, sign-off, retro
- Card 548 remaining D302 retro voices before GitHub Done
- Coach-ledger side fixes
- Muse coach FileNotFoundError follow-ups
- Open process coach findings: AC-363, AC-364, AC-366, AC-367, AC-368, AC-370, AC-371, AC-372; CC-018, CC-019, CC-020, CC-021; WARN AC-362, AC-365, AC-369. Owner 20:30: process-rule findings wait for the retro. Owner 20:32 ESUC was the allowed unblock and is done.
- At the next retro: list process/tooling cards (556, 554, 553, 551, 550, 549, 548, 542, 541, 538, 534, 530, 527, 524, 523, 520, 515, 514, 468, 465, 440 and the rest), move each into the retro, take them off the board

## ESUC (owner 20:32, done)

- RED 64c7247: Ready check refuses a missing Dimensions answer and a yes with no fix
- GREEN 0557acb: `scripts/board/CARD.template.md`, TWA D258 Ready-check sentence, `check_dimensions` in `scripts/check-story-persona.py` and `new_card.check_draft`
- Card 166 answers on issue #166 (all no): Environment no; Scope no; Unknown no; Communication no
- Push: 70718e0 then 64c7247..0557acb on origin (second try after untracked `.mob/records/166/esuc-red.txt` home-path hits blocked the first)

## Pick up here

1. Card 166 product, test-first, non-author review. Parts 1 and 3 exist on `card-166` (`wt-166`, ee5416d) and never reached main; merge or port onto current main behind a default-off feature flag (D136/D315). Part 2 (GRAMMAR.md / cheat sheet re-freeze and LLM check) is still owed.
2. ESUC GREEN 0557acb was facilitator-authored; a non-author review of that Ready-check is still owed before or with the first 166 product commit.
3. A coach FAIL on product work stops the line. Process-rule coach findings go on the retro list (20:30). Do not open new process cards. Do not work 556/551/548.
4. After every commit: cycle line, then `wake-coach.ps1 -Wait`. Push through Git Bash `.mob/records/push/push_main.sh`.
5. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach; never write the local account name.

## Rules

- Every commit goes through `git commit` and its hooks. No commit-tree, no `--no-verify`.
- Push every commit through Git Bash `.mob/records/push/push_main.sh`.
- One facilitator, one coach.
