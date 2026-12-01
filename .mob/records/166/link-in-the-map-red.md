# Card 166 parts 1 and 3 RED (flag `link-in-the-map`)

Parent: e019698. In-process adapter tests; no nested `dotnet` of generated projects.

Command:

```
dotnet test tests/Avowry.Compiler.Tests --filter FullyQualifiedName~FeatureFlagsTests --nologo --disable-build-servers
dotnet test tests/Avowry.Acceptance.Tests --filter FullyQualifiedName~LinkInTheMap166 --nologo --disable-build-servers
```

FeatureFlagsTests: 3 passed.

LinkInTheMap166: 1 passed (Off), 2 failed (On).

Off still emits `class AvowAttribute`, `[Avow(`, empty template maps, `.avowry` in comments, and `// ping input.n`.

On failures:

- `On_drops_AvowAttribute_and_returns_the_template_text_on_the_compilation_output` — generated C# still holds `[Avow("ping {n: Int}"`.
- `On_strips_comments_that_name_the_source_file_or_copy_a_step` — Avows header still says `Change the .avowry source`.

Flag plumbing (FLAGS.md, FeatureFlags, CSharpProvider constructor, empty template maps on CompilationOutput) is in this commit so the tests compile. The generator does not yet read the flag.
