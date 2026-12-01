# Card 166 review RED (copilot CHANGES on a61148e)

Parent: 6670278. Two new On tests fail on current generator.

Command: `dotnet test tests/Avowry.Acceptance.Tests --filter FullyQualifiedName~LinkInTheMap166 --nologo --disable-build-servers`

3 passed, 2 failed:

- `On_strips_spec_comments_that_restate_the_steps` — `// Given input` still generated.
- `On_puts_the_handler_opening_brace_on_its_own_line` — `Probe.Api/Probe.cs.cs: {    public static void Handle(ProbeRequest input)`.
