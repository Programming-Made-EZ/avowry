# Facilitator handoff (grok one-shot, Dispatch 21:55 PT 2026-11-30)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261130-2155. Picker PICK copilot; Dispatch override to grok (copilot has no proven facilitator launch path on this machine yet; rotation fairness is a retro item).
- **Owner standing rules (live call 20:24-20:32 PT, inbox 20:30/20:31/20:32):** product only during sprints; process-change ideas and process-rule coach findings wait for the retrospective; process work only if strictly required to unblock product already in flight, and then only that minimal unblock. Retros cover product, team, organization and individual; only product items go on the product board. ESUC Dimensions of Difficulty on every story: on origin.
- **HEAD at this handoff:** b3ed07b on origin.
- **Product next:** card 166 (In Progress). First slice of parts 1 and 3 is on main behind default-off flag `link-in-the-map`. Remaining 166 work is still owed.

## Landed this run (on origin)

- ESUC GREEN 0557acb non-author review: copilot CHANGES; finding 3 adopted (end-anchored mitigation forms). RED 2903362, GREEN e019698. Findings 1 and 2 not adopted (disposition `.mob/records/166/esuc-review-disposition.md`).
- Flag `link-in-the-map` (D136): `docs/FLAGS.md`, `FeatureFlags`, CLI `--enable` / `AVOWRY_FEATURES` through that class.
- RED 0496bf5 / GREEN a61148e: Off still emits `AvowAttribute`; On drops it, fills template maps, strips `.avowry` / step-copy comments.
- Copilot review of that GREEN: CHANGES (spec comments; handler brace). RED 5231138 / GREEN b3ed07b. Tests: `LinkInTheMap166` 5 passed.
- Evidence: `.mob/records/166/link-in-the-map-*.md`.

## Still owed on card 166

- Part 1 remainder: source-map `template` field (dual-path WriteMap; Off maps unchanged), `avowry trace` template line, bench scorer reads the map instead of `AvowAttribute`, `AvowAttribute` reserved-name switch when On.
- Part 3 remainder: remaining D285 comment verdicts on Tasks/orders goldens and `reference/csharp`; do not merge `card-166` wholesale.
- Part 2: GRAMMAR.md / cheat-sheet re-freeze and LLM check (codex quota-reached, reset Dec 5 11:55 AM).
- Port from `card-166` / `wt-166` at ee5416d, behind the same flag, test-first, non-author review.

## Parked for the retrospective (do not work; do not open new process cards)

- Card 556 remaining D335 criterion 2/3 BLUE and related process repairs
- Card 551 trail with interrupts:536, ship, sign-off, retro
- Card 548 remaining D302 retro voices before GitHub Done
- Coach-ledger side fixes
- Muse coach FileNotFoundError follow-ups
- Open process coach findings: AC-364, AC-366, AC-367, AC-368, AC-370, AC-371, AC-372, AC-374, AC-378, AC-379; CC-018 through CC-021; WARN AC-365, AC-373, AC-377. Owner 20:30: process-rule findings wait for the retro. A coach FAIL on product work stops the line.
- At the next retro: list process/tooling cards (556, 554, 553, 551, 550, 549, 548, 542, 541, 538, 534, 530, 527, 524, 523, 520, 515, 514, 468, 465, 440 and the rest), move each into the retro, take them off the board

## Pick up here

1. Card 166 remaining parts 1 and 3: source-map `template` field, trace, bench scorer, goldens/reference, reserved-name switch. Test-first, default-off `link-in-the-map`, non-author review. Then part 2.
2. A coach FAIL on product work stops the line. Process-rule coach findings go on the retro list (20:30). Do not open new process cards. Do not work 556/551/548.
3. After every commit: cycle line, then `wake-coach.ps1 -Wait`. Push through Git Bash `.mob/records/push/push_main.sh`.
4. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach; never write the local account name.

## Rules

- Every commit goes through `git commit` and its hooks. No commit-tree, no `--no-verify`.
- Push every commit through Git Bash `.mob/records/push/push_main.sh`.
- One facilitator, one coach.
