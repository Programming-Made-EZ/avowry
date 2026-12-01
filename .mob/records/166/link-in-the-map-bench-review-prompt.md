# Non-author review of card 166 bench-scorer RED/GREEN

You are a read-only reviewer. Do not edit files, do not commit, do not push, do not start other seats. TRY TO BREAK the change. Reply with exactly one of:

- `SIGN-OFF` and any MINOR findings
- `CHANGES` and the blocking findings that must be fixed before more 166 product lands

RED: b0ee154 (`Card 166 RED: bench scorer still ignores the map`).
GREEN: e5b6c74 (`Card 166 GREEN: bench scorer reads the map, AvowAttribute Off fallback`).
Author: grok facilitator ctx-fac-grok-20261201-0655. You are a different family.

## What GREEN claims

- Flag `link-in-the-map` stays default off.
- The bench scorer writes a candidate `*.avowrymap.json` at generation time and reads endpoint `template` values from it.
- Generated `FindByRoute` uses that `RouteTemplates` table first, then `AvowAttribute` / `GetCustomAttributes` (Off dual path).
- Off still reflects on `AvowAttribute` (test `Off_bench_scorer_still_reflects_on_AvowAttribute`).
- On reserved-name pin: a type named `AvowAttribute` compiles as the author's `record AvowAttribute` when the flag is on.
- `FeatureFlags.FromEnvironmentAndArgs([])` so `AVOWRY_FEATURES` can turn On for the scorer compile.

Evidence: `.mob/records/166/link-in-the-map-bench-red.md`, `.mob/records/166/link-in-the-map-bench-green.md`. Tests: `LinkInTheMap166` 14 passed.

Not in this GREEN: remaining D285 comment verdicts on Tasks/orders goldens and `reference/csharp`; part 2 GRAMMAR.md / cheat-sheet re-freeze; moving the CLI `WriteMap` into a shared `SourceMapWriter` (R166-1 on `card-166`).

## Files to read

- `git show b0ee154` and `git show e5b6c74`
- `tools/Avowry.Bench/Program.cs` (`ScoreExecuted`, `WriteScorerMap`, `ReadEndpointTemplatesFromMap`, `GenerateEndpointOutcomeTests`, `FindByRoute`)
- `tests/Avowry.Acceptance.Tests/LinkInTheMap166.cs`
- `.mob/records/166/slice.md` (part 1: bench scorer reads the map)

## Break it

- Off FindByRoute must still work when the map has no `template` field (AvowAttribute path).
- On FindByRoute must not need AvowAttribute when the map holds endpoint templates.
- The scorer must not enable `link-in-the-map` by default.
- `FeatureFlags` must remain the only reader of `AVOWRY_FEATURES`.
- Empty `RouteTemplates` must still compile in the generated harness.
