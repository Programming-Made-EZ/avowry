using System.Text.RegularExpressions;
using Avowry.Acceptance.Tests.Support;

namespace Avowry.Acceptance.Tests;

// Card 166 part 2 (D336): GRAMMAR.md and the cheat sheet describe the source map and
// `avowry trace` instead of `[Avow]` / AvowAttribute. The pages themselves change;
// Off generated C# may still emit the attribute until the flag is removed at Done.
public class PatternDocs166
{
    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-2")]
    public void Grammar_pipeline_links_each_symbol_from_the_source_map_and_avowry_trace()
    {
        // Given the working-tree grammar
        var grammar = File.ReadAllText(RepoPaths.Find("docs", "GRAMMAR.md"));

        // When a reader looks at the compilation-pipeline paragraph
        // Then it names the source map and `avowry trace`, not an attribute on the generated type
        Assert.Contains(
            "Each generated target symbol is linked from the source map, not from an attribute on the generated type.",
            grammar,
            StringComparison.Ordinal);
        Assert.Contains(
            "`avowry trace` prints the map record, including the template text the symbol came from.",
            grammar,
            StringComparison.Ordinal);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-2")]
    public void Grammar_pipeline_no_longer_describes_the_Avow_attribute()
    {
        // Given the working-tree grammar
        var grammar = File.ReadAllText(RepoPaths.Find("docs", "GRAMMAR.md"));

        // When a reader looks for the old attribute sentence
        // Then that sentence is gone
        Assert.DoesNotContain(
            """Each generated target symbol carries its source avow (C#: `[Avow("...")]` attribute)""",
            grammar,
            StringComparison.Ordinal);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-2")]
    public void AV341_row_does_not_reserve_AvowAttribute()
    {
        // Given the diagnostics table in the working-tree grammar
        var grammar = File.ReadAllText(RepoPaths.Find("docs", "GRAMMAR.md"));
        var row = Regex.Match(grammar, @"(?m)^\| `AV341` \|.*$");

        // When the AV341 reserved-name row is read
        // Then AvowAttribute is not among the reserved type names (R166-3 M6)
        Assert.True(row.Success, "docs/GRAMMAR.md has no AV341 table row");
        Assert.DoesNotContain("`AvowAttribute`", row.Value, StringComparison.Ordinal);
        Assert.Contains("`AvowryFailure`", row.Value, StringComparison.Ordinal);
        Assert.Contains("`Avows`", row.Value, StringComparison.Ordinal);
        Assert.Contains("`AvowSpecs`", row.Value, StringComparison.Ordinal);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-2")]
    public void Cheat_sheet_says_avowry_trace_reads_the_source_map()
    {
        // Given the working-tree cheat sheet
        var sheet = File.ReadAllText(RepoPaths.Find("docs", "CHEATSHEET.md"));

        // When a reader looks for how to recover a generated symbol
        // Then the sheet names `avowry trace` and the source map
        Assert.Contains("`avowry trace` reads the source map.", sheet, StringComparison.Ordinal);
    }
}
