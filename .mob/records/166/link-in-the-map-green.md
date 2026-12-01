# Card 166 parts 1 and 3 GREEN (flag `link-in-the-map`)

Parent: 0496bf5. After RED `.mob/records/166/link-in-the-map-red.md`.

Command:

```
dotnet test tests/Avowry.Compiler.Tests --filter FullyQualifiedName~FeatureFlagsTests --nologo --disable-build-servers
dotnet test tests/Avowry.Acceptance.Tests --filter "FullyQualifiedName~GeneratedCodeUsesAvowryNames|FullyQualifiedName~LinkInTheMap166" --nologo --disable-build-servers
```

FeatureFlagsTests: 3 passed.
LinkInTheMap166: 3 passed (Off and both On).
GeneratedCodeUsesAvowryNames: 1 passed (default off still emits AvowAttribute).

The C# adapter reads `FeatureFlags.LinkInTheMap`. On: no `AvowAttribute` / `[Avow(`, template maps filled, comments no longer name `.avowry` or copy the Probe step. Off: previous output. The CLI parses `--enable` / `AVOWRY_FEATURES` through `FeatureFlags` and passes flags into `CSharpProvider`.
