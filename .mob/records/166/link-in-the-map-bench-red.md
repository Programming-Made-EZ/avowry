# Card 166 bench-scorer RED (flag `link-in-the-map`)

Parent: 81419e9. Dual-path FindByRoute still reflects only on `AvowAttribute`. On maps already write `template` (b4c75e6).

Command: `dotnet test tests/Avowry.Acceptance.Tests --filter FullyQualifiedName~LinkInTheMap166 --nologo --disable-build-servers`

Heavy lock: taken 2026-12-01T15:13:45Z PID=39464 WINPID=39464 OWNER=avowry; released 2026-12-01T15:14:01Z.

13 tests: 12 passed, 1 failed.

Passed: existing eleven; `Off_bench_scorer_still_reflects_on_AvowAttribute`.

Failed:

- `The_bench_scorer_reads_the_candidates_map_when_it_builds_the_route_table` — `tools/Avowry.Bench/Program.cs` has no `.avowrymap.json` and no `"template"` field read. FindByRoute still uses `GetCustomAttributes` / `AvowAttribute` only.

On reserved-name pin: a type named `AvowAttribute` already compiles when On (`record AvowAttribute`, skip in `RequireNoReservedNames` from a61148e). Held for the green as a pin of that skip, not this red.

inbox_open.py: open entries: 66; unparsed lines: 0

