using Avowry.Adapters.CSharp;
using Avowry.Compiler;

namespace Avowry.Acceptance.Tests;

// Card 166, parts 1 and 3, behind the default-off flag link-in-the-map (D136).
// Off leaves generated C# and the compilation output unchanged. On moves the [Avow] link into
// CompilationOutput template maps, drops AvowAttribute from generated C#, and strips comments
// that name the .avowry file or copy a step's source (D285).
public class LinkInTheMap166
{
    private const string ProbeSource = """
        module Probe

        avow to "ping {n: Int}"
          native csharp
            return;

        endpoint Probe : POST /probe
          input
            n: Int
          steps
            ping input.n
        """;

    private const string ProbeWithSpecSource = """
        module Probe

        avow to "ping {n: Int}"
          native csharp
            return;

        endpoint Probe : POST /probe
          input
            n: Int
          steps
            ping input.n
          spec "pings"
            given input { n: 1 }
            when handled
            then succeeds
        """;

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "Off")]
    public void Off_still_emits_AvowAttribute_and_leaves_the_template_maps_empty()
    {
        // Given the C# adapter with the flag off (the default)
        var output = Compile(on: false);
        var generated = string.Join("\n", output.Files.Values);

        // Then generated C# still holds the attribute and its class, and the template maps stay empty
        Assert.Contains("class AvowAttribute", generated, StringComparison.Ordinal);
        Assert.Contains("[Avow(", generated, StringComparison.Ordinal);
        Assert.Empty(output.AvowTemplates);
        Assert.Empty(output.EndpointTemplates);
        Assert.Contains(".avowry", generated, StringComparison.Ordinal);
        Assert.Contains("// ping input.n", generated, StringComparison.Ordinal);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "On")]
    public void On_drops_AvowAttribute_and_returns_the_template_text_on_the_compilation_output()
    {
        // Given the C# adapter with link-in-the-map on
        var output = Compile(on: true);
        var generated = string.Join("\n", output.Files.Values);

        // Then no generated file holds [Avow( or AvowAttribute
        Assert.DoesNotContain("[Avow(", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("AvowAttribute", generated, StringComparison.Ordinal);

        // And the adapter returns the texts the attributes used to carry
        Assert.Equal(["ping {n: Int}"], output.AvowTemplates.Values);
        Assert.Equal(["endpoint Probe : POST /probe"], output.EndpointTemplates.Values);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-3")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "On")]
    public void On_strips_comments_that_name_the_source_file_or_copy_a_step()
    {
        // Given the C# adapter with link-in-the-map on
        var output = Compile(on: true);
        var generated = string.Join("\n", output.Files.Where(file => file.Key.EndsWith(".cs", StringComparison.Ordinal)).Select(file => file.Value));

        // Then no generated C# names the .avowry file or copies the step source into a comment
        Assert.DoesNotContain(".avowry", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("// ping input.n", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("native csharp", generated, StringComparison.Ordinal);
        Assert.Contains("// Emitted by the Avowry C# provider.", generated, StringComparison.Ordinal);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-3")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "On")]
    public void On_puts_the_handler_opening_brace_on_its_own_line()
    {
        // Given the C# adapter with link-in-the-map on
        var output = Compile(on: true);

        // Then no generated C# line starts with `{` and then more text (R166-2)
        var findings = output.Files.Where(file => file.Key.EndsWith(".cs", StringComparison.Ordinal))
            .SelectMany(file => file.Value.Replace("\r\n", "\n", StringComparison.Ordinal).Split('\n')
                .Where(line => line.StartsWith('{') && line.Length > 1)
                .Select(line => $"{file.Key}: {line}"))
            .ToArray();
        Assert.True(findings.Length == 0, string.Join("\n", findings));
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-3")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "On")]
    public void On_strips_spec_comments_that_restate_the_steps()
    {
        // Given an endpoint with a spec, compiled with link-in-the-map on
        var flags = FeatureFlags.Enable(FeatureFlags.LinkInTheMap);
        var output = AvowryCompiler.Compile(ProbeWithSpecSource, new CSharpProvider(flags), "Probe.avowry");
        var generated = string.Join("\n", output.Files.Where(file => file.Key.EndsWith(".cs", StringComparison.Ordinal)).Select(file => file.Value));

        // Then no generated comment restates Given / When handled / Then (D285, R166-3 M1)
        Assert.DoesNotContain("// Given", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("// When handled", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("// Then", generated, StringComparison.Ordinal);
    }

    private static CompilationOutput Compile(bool on)
    {
        var flags = on ? FeatureFlags.Enable(FeatureFlags.LinkInTheMap) : FeatureFlags.None;
        return AvowryCompiler.Compile(ProbeSource, new CSharpProvider(flags), "Probe.avowry");
    }
}
