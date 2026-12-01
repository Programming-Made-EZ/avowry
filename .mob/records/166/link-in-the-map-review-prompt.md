# Non-author review of card 166 link-in-the-map RED/GREEN

You are a read-only reviewer. Do not edit files, do not commit, do not push, do not start other seats. TRY TO BREAK the change. Reply with exactly one of:

- `SIGN-OFF` and any MINOR findings
- `CHANGES` and the blocking findings that must be fixed before more 166 product lands

RED: 0496bf5 (`Card 166 RED: link-in-the-map Off passes, On generator tests fail`).
GREEN: a61148e (`Card 166 GREEN: link-in-the-map On drops AvowAttribute behind the flag`).
Author: grok facilitator ctx-fac-grok-20261130-2155. You are a different family.

## What GREEN claims

- Flag `link-in-the-map` is registered in `docs/FLAGS.md` (D136). Default off.
- `FeatureFlags` is the only reader of `AVOWRY_FEATURES` and `--enable NAME`.
- Off: generated C# still holds `AvowAttribute` / `[Avow(`, template maps empty, comments still name `.avowry` and copy the Probe step.
- On: no `AvowAttribute` / `[Avow(`, `AvowTemplates` / `EndpointTemplates` filled, comments no longer name `.avowry` or copy `// ping input.n`, endpoint header is `// Emitted by the Avowry C# provider.`
- CLI `avowry build` parses `--enable` through `FeatureFlags` and passes flags into `CSharpProvider`.
- Existing `GeneratedCodeUsesAvowryNames` still passes (default off).

Evidence: `.mob/records/166/link-in-the-map-red.md`, `.mob/records/166/link-in-the-map-green.md`.

This is a first slice of card 166 parts 1 and 3, behind the flag. Not yet in this GREEN: source-map `template` field, `avowry trace` template line, bench scorer reading the map, remaining D285 comment verdicts on Tasks/orders, goldens/reference, part 2 docs re-freeze.

## Files to read

- `git show 0496bf5` and `git show a61148e`
- `docs/FLAGS.md`
- `src/Avowry.Compiler/FeatureFlags.cs`
- `src/Avowry.Compiler/CompilationOutput.cs`
- `src/Avowry.Adapters.CSharp/CSharpProvider.cs` (constructor, `LinkInTheMap`, Runtime, Avows, AppendAvow, StepsBody, EndpointFile, EndpointSpecs, EffectFreeEndpointSpecs, RequireNoReservedNames)
- `src/Avowry.Cli/Program.cs` (FeatureFlags.FromEnvironmentAndArgs / WithoutEnable / CSharpProvider(flags))
- `tests/Avowry.Acceptance.Tests/LinkInTheMap166.cs`
- `tests/Avowry.Compiler.Tests/FeatureFlagsTests.cs`
- `.mob/records/166/slice.md` (parts 1 and 3)

## Break it

- Off path must be identical for the Probe fixture (attribute, comments, empty maps).
- On path must not leak `.avowry` or `native csharp` into generated C#.
- `FeatureFlags` must not read process environment in a way that flakes parallel tests (tests use the two-arg overload).
- `--enable` must not be read outside `FeatureFlags`.
- Default `new CSharpProvider()` must stay off.
