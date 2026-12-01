# Non-author review of card 166 map/trace RED/GREEN

You are a read-only reviewer. Do not edit files, do not commit, do not push, do not start other seats. TRY TO BREAK the change. Reply with exactly one of:

- `SIGN-OFF` and any MINOR findings
- `CHANGES` and the blocking findings that must be fixed before more 166 product lands

RED: b2c327f (`Card 166 RED: On map and trace still omit the template field`).
GREEN: b4c75e6 (`Card 166 GREEN: On maps write template last; trace prints the line`).
Author: grok facilitator ctx-fac-grok-20261130-2155. You are a different family.

## What GREEN claims

- Flag `link-in-the-map` stays default off.
- Off CLI maps omit the `template` property (same shape as before this slice).
- On CLI maps write `template` as the last property of every record: avow = adapter Signature, endpoint = `endpoint Name : VERB /route`, step/failure = `""`. schemaVersion stays 1.
- `avowry trace` prints a line whose trimmed text is `template <text>` when the field is non-empty.
- A planted map without `template` still traces and prints no template line (card 172 maps).
- A planted `"template": null` traces as empty (R166-3 M4): exit 0, no template line, no exception.
- Trace prints the map's text; it does not recompute a signature.

Evidence: `.mob/records/166/link-in-the-map-map-red.md`, `.mob/records/166/link-in-the-map-map-green.md`. Tests: `LinkInTheMap166` 11 passed.

Not in this GREEN: bench scorer reading the map, remaining D285 comment verdicts on Tasks/orders goldens/reference, AvowAttribute reserved-name test pin, part 2 docs re-freeze.

## Files to read

- `git show b2c327f` and `git show b4c75e6`
- `src/Avowry.Cli/Program.cs` (`WriteMap`, `Records`, `Print`, `MapRecord`)
- `tests/Avowry.Acceptance.Tests/LinkInTheMap166.cs`
- `.mob/records/166/slice.md` (part 1: template field and trace)

## Break it

- Off maps must not gain a `template` key.
- On maps must place `template` last, after `csHash`.
- JSON null and a missing field must both be empty (no throw, no template line).
- Trace must not invent template text the map does not hold.
- `--enable` must still be read only through `FeatureFlags`.
