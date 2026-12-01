# Facilitator handoff (grok one-shot, Dispatch 08:55 PT 2026-12-01)

- **Seat:** grok grok-4.6, ctx-fac-grok-20261201-0855. Picker PICK grok (copilot and cursor also eligible).
- **Owner standing rules (live call 20:24-20:32 PT, inbox 20:30/20:31/20:32):** product only during sprints; process-change ideas and process-rule coach findings wait for the retrospective; process work only if strictly required to unblock product already in flight, and then only that minimal unblock. Retros cover product, team, organization and individual; only product items go on the product board. ESUC Dimensions of Difficulty on every story: on origin.
- **HEAD at pickup:** 246ee8a on origin (MOB.md as_of 705c335). Product tip 705c335.
- **Product next:** card 166 (In Progress), part 2. This run is in flight.

## Landed this run (on origin)

- Leftover 2155 coach/push-log and card 176 isolation snapshots committed at launch 81419e9.
- Bench-scorer RED b0ee154 / GREEN e5b6c74: FindByRoute reads map templates first, then AvowAttribute (Off dual path). Default-off flag `link-in-the-map`. On reserved-name pin: `record AvowAttribute` compiles. Tests: `LinkInTheMap166` 17 passed.
- Copilot ctx-166-bench-q SIGN-OFF on e5b6c74 (1dda177). Process started 15:58:42Z after b69f3dc was on origin (push ended 15:58:22Z). No findings.
- D285 Tasks/orders comment pins 705c335 (born-green): Off golden and `reference/csharp` stay Off-shaped; On Tasks demo and orders fixture have no `.avowry` / `native csharp` / `// When handled` / `// Given` comments.
- ctx-fac-grok-20261201-0855 launch 14f636e; D336 proposal 42405ff; voters f62def6; adopted f408301 (4 counted Yes: architect copilot, qa copilot, dev cursor, decider cursor; grok coach/auditlens no vote, D171 uncounted).
- Card 166 part 2 RED: `PatternDocs166` 4 failed on unchanged GRAMMAR.md / CHEATSHEET.md.

## Still owed on card 166

- Part 2: D336 adopted. RED is written. GREEN of GRAMMAR.md / cheat-sheet (source map and `avowry trace`; AV341 drops AvowAttribute) then grok+copilot LLM checks via `scripts/run-llm-check.py`. Codex quota-reached until Dec 5 11:55 AM; llm-check-codex.json is historical until then. Bar 6 seating is grok+copilot.
- Do not merge `~/projects/wt-166` branch `card-166` at ee5416d wholesale (always-on map / SourceMapWriter). R166-1 SourceMapWriter extract is still deferred.

## Parked for the retrospective (do not work; do not open new process cards)

- Card 556 remaining D335 criterion 2/3 BLUE and related process repairs
- Card 551 trail with interrupts:536, ship, sign-off, retro
- Card 548 remaining D302 retro voices before GitHub Done
- Coach-ledger side fixes
- Muse coach FileNotFoundError follow-ups
- Open process coach findings: AC-364, AC-366, AC-367, AC-368, AC-370, AC-371, AC-372, AC-374, AC-378, AC-379, AC-380, AC-381, AC-382, AC-383, AC-384, AC-385, AC-386; CC-018 through CC-021; WARN AC-365, AC-373, AC-377. Owner 20:30: process-rule findings wait for the retro. A coach FAIL on product work stops the line.
- AC-379/380/381/384 treated seat_log launch-row timestamps as process start. Actual copilot processes started after the launch commits were on origin (ctx-166-bench-q 15:58:42Z after b69f3dc). AC-385/386 follow from that. Parked.
- At the next retro: list process/tooling cards (556, 554, 553, 551, 550, 549, 548, 542, 541, 538, 534, 530, 527, 524, 523, 520, 515, 514, 468, 465, 440 and the rest), move each into the retro, take them off the board

## Pick up here

1. Card 166 part 2: D336 adopted (4 counted Yes). RED is written (`PatternDocs166`, 4 failed on HEAD f408301; docs unchanged). Next: one GREEN matching the D336 content plan (GRAMMAR pipeline sentence + AV341 drops AvowAttribute + CHEATSHEET "`avowry trace` reads the source map." dropping "No `else`: plain call."; token cap 700; refreeze-166 hashes + R1 newest freeze marker + Bar6 names grok+copilot). Then grok+copilot LLM checks via `scripts/run-llm-check.py`. Flag `link-in-the-map` stays default-off. Non-author review of the green (copilot/cursor).
2. A coach FAIL on product work stops the line. Process-rule coach findings go on the retro list (20:30). Do not open new process cards. Do not work 556/551/548.
3. After every commit: cycle line, then `wake-coach.ps1 -Wait`. Push through Git Bash `.mob/records/push/push_main.sh`. MOB.md-only commits reset the stale counter; a commit that mixes MOB.md with other files still counts as non-MOB (`rev-list :(exclude)MOB.md`).
4. **Rules:** Git Bash `push_main.sh`; no force-push; no `--no-verify`; stop Claude only with `claude stop <id>`; one facilitator, one coach; never write the local account name.

## Rules

- Every commit goes through `git commit` and its hooks. No commit-tree, no `--no-verify`.
- Push every commit through Git Bash `.mob/records/push/push_main.sh`.
- One facilitator, one coach.
