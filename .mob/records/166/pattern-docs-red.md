# Card 166 part 2 RED (D336 content plan needles)

Parent: f408301 (D336 adopted). Tests in `tests/Avowry.Acceptance.Tests/PatternDocs166.cs`. Docs unchanged.

Command:

```
dotnet test tests/Avowry.Acceptance.Tests --filter FullyQualifiedName~PatternDocs166 --nologo --disable-build-servers
```

Heavy lock: not taken (filtered acceptance, 4 tests, 13 ms).

Failed: 4. Passed: 0. Skipped: 0.

- `Grammar_pipeline_links_each_symbol_from_the_source_map_and_avowry_trace` — Assert.Contains failed: GRAMMAR.md compilation-pipeline paragraph still has no "Each generated target symbol is linked from the source map, not from an attribute on the generated type."
- `Grammar_pipeline_no_longer_describes_the_Avow_attribute` — Assert.DoesNotContain failed at pos 21327: the old sentence `Each generated target symbol carries its source avow (C#: `[Avow("...")]` attribute)` is still present.
- `AV341_row_does_not_reserve_AvowAttribute` — Assert.DoesNotContain failed at pos 91 of the AV341 row: the row still lists `` `AvowAttribute` ``. `` `AvowryFailure` ``, `` `Avows` ``, and `` `AvowSpecs` `` remain.
- `Cheat_sheet_says_avowry_trace_reads_the_source_map` — Assert.Contains failed: CHEATSHEET.md has no "`avowry trace` reads the source map." First paragraph still ends with `No `else`: plain call.`

Flag `link-in-the-map` stays default-off. Bound pages are not edited in this commit.

inbox_open.py: open entries: 72; unparsed lines: 0
