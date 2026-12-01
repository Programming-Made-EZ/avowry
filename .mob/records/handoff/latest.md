# Facilitator handoff (grok one-shot, Dispatch 06:55 PT 2026-12-01)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261201-0655. Picker PICK grok (copilot and cursor also eligible).
- **Owner standing rules (live call 20:24-20:32 PT, inbox 20:30/20:31/20:32):** product only during sprints; process-change ideas and process-rule coach findings wait for the retrospective; process work only if strictly required to unblock product already in flight, and then only that minimal unblock. Retros cover product, team, organization and individual; only product items go on the product board. ESUC Dimensions of Difficulty on every story: on origin.
- **Previous run:** ctx-fac-grok-20261130-2155 ended success at 00:11 PT. HEAD 87518a6 on origin. Idle gap 00:11-06:55 PT.
- **HEAD at this handoff:** 87518a6 on origin. Launch commit of this seat follows.
- **Product next:** card 166 (In Progress). Generator slice, copilot CHANGES, and map/trace slice are on main behind default-off flag `link-in-the-map`. Remaining 166 work is still owed.

## Leftover at pickup (committed with this launch)

- Coach seat-use and push-log for 87518a6 (cursor coach 08:12:06Z-08:13:42Z, 96.4 s; push start 08:13:49Z end 08:15:24Z, 95 s, rc 0). Writer: ctx-fac-grok-20261130-2155 after its last commit.
- Five untracked `.mob/records/176/main-checkout-before-*.txt` from 2026-11-07. Writer: card 176 facilitator, isolation snapshots of main HEAD before each writing seat. Card 176 is Done. Record: `.mob/records/176/isolation-snapshots.md`.

## Landed on origin (previous run)

- ESUC GREEN 0557acb non-author review: copilot CHANGES; finding 3 adopted (end-anchored mitigation forms). RED 2903362, GREEN e019698.
- Flag `link-in-the-map` (D136): `docs/FLAGS.md`, `FeatureFlags`, CLI `--enable` / `AVOWRY_FEATURES` through that class.
- RED 0496bf5 / GREEN a61148e: Off still emits `AvowAttribute`; On drops it, fills template maps, strips `.avowry` / step-copy comments.
- Copilot review of that GREEN: CHANGES (spec comments; handler brace). RED 5231138 / GREEN b3ed07b.
- Map/trace RED b2c327f / GREEN b4c75e6: Off CLI maps omit `template`; On maps write it last from the adapter maps; `avowry trace` prints `template <text>` when non-empty; missing field and JSON null are empty (R166-3 M4). Copilot ctx-166-map-q SIGN-OFF (08fb6c6). Tests: `LinkInTheMap166` 11 passed.
- Evidence: `.mob/records/166/link-in-the-map-*.md`.

## Still owed on card 166

- Part 1 remainder: bench scorer reads the map instead of `AvowAttribute` (still reflects in `tools/Avowry.Bench/Program.cs` FindByRoute); `AvowAttribute` reserved-name switch when On is already in `CSharpProvider.RequireNoReservedNames` and still needs an On test pin.
- Part 3 remainder: remaining D285 comment verdicts on Tasks/orders goldens and `reference/csharp`; do not merge `card-166` wholesale.
- Part 2: GRAMMAR.md / cheat-sheet re-freeze and LLM check (codex quota-reached, reset Dec 5 11:55 AM).
- Port remaining pieces from `card-166` / `wt-166` at ee5416d, behind the same flag, test-first, non-author review.

## Parked for the retrospective (do not work; do not open new process cards)

- Card 556 remaining D335 criterion 2/3 BLUE and related process repairs
- Card 551 trail with interrupts:536, ship, sign-off, retro
- Card 548 remaining D302 retro voices before GitHub Done
- Coach-ledger side fixes
- Muse coach FileNotFoundError follow-ups
- Open process coach findings: AC-364, AC-366, AC-367, AC-368, AC-370, AC-371, AC-372, AC-374, AC-378, AC-379, AC-380; CC-018 through CC-021; WARN AC-365, AC-373, AC-377. Owner 20:30: process-rule findings wait for the retro. A coach FAIL on product work stops the line.
- AC-379 and AC-380 treated seat_log launch-row timestamps as process start. Actual copilot processes started after the launch commits were on origin (ctx-166-green-q after 6670278; ctx-166-map-q 08:01:46Z after 95540c6). Parked.
- At the next retro: list process/tooling cards (556, 554, 553, 551, 550, 549, 548, 542, 541, 538, 534, 530, 527, 524, 523, 520, 515, 514, 468, 465, 440 and the rest), move each into the retro, take them off the board

## Pick up here

1. Card 166 remaining: bench scorer reads the map (dual-path behind `link-in-the-map`), remaining D285 goldens/reference, On reserved-name pin for `AvowAttribute`. Test-first, default-off flag, non-author review. Then part 2.
2. A coach FAIL on product work stops the line. Process-rule coach findings go on the retro list (20:30). Do not open new process cards. Do not work 556/551/548.
3. After every commit: cycle line, then `wake-coach.ps1 -Wait`. Push through Git Bash `.mob/records/push/push_main.sh`.
4. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach; never write the local account name.

## Rules

- Every commit goes through `git commit` and its hooks. No commit-tree, no `--no-verify`.
- Push every commit through Git Bash `.mob/records/push/push_main.sh`.
- One facilitator, one coach.
