# Card 166 bench-scorer GREEN (flag `link-in-the-map`)

Parent: b0ee154. After RED `.mob/records/166/link-in-the-map-bench-red.md`.

Command: `dotnet test tests/Avowry.Acceptance.Tests --filter FullyQualifiedName~LinkInTheMap166 --nologo --disable-build-servers`

Heavy lock: taken 2026-12-01T15:20:44Z PID=55888 WINPID=55888 OWNER=avowry; released 2026-12-01T15:21:12Z.

LinkInTheMap166: 14 passed.

The bench scorer writes a candidate `*.avowrymap.json` at generation time and embeds endpoint `template` values into `RouteTemplates`. FindByRoute uses that table first, then `AvowAttribute` (Off dual path). Default-off: `FeatureFlags.FromEnvironmentAndArgs([])` so `AVOWRY_FEATURES` can turn On.

Also pinned: `On_a_type_named_AvowAttribute_is_not_reserved` (`record AvowAttribute` compiles when On; skip from a61148e).

Refactor: none needed. Dual-path is the green.

inbox_open.py: open entries: 67; unparsed lines: 0
