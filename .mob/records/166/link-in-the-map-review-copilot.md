CHANGES

Copilot (auto / MAI Code 2 Flash), ctx-166-green-q, read-only. Fresh probe 2026-12-01T07:00:38Z. Launch row committed and pushed on 6670278 before this process started. Targeted tests re-run: FeatureFlagsTests 3 passed, LinkInTheMap166 3 passed, GeneratedCodeUsesAvowryNames 1 passed.

1. **BLOCKING** — `CSharpProvider.cs` EndpointSpecs / EffectFreeEndpointSpecs (about 886, 938): On mode still emits `// Given input`, `// When handled`, and `// Then ...` spec comments. D285 / R166-3 M1: no spec comment that restates the spec's steps. Remove those comments when `link-in-the-map` is on.

2. **BLOCKING** — `CSharpProvider.cs` EndpointFile (about 739): On mode still opens the handler class as `{    public static` on one line. R166-2: restore the newline after the handler class opening brace when the flag is on. Off stays as today's output.
