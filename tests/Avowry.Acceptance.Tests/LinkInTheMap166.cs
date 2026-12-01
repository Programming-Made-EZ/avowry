using System.Security.Cryptography;
using System.Text;
using System.Text.Json;
using System.Text.Json.Nodes;
using Avowry.Acceptance.Tests.Support;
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

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "Off")]
    public async Task Off_cli_map_omits_the_template_field()
    {
        // Given a Probe module built with the flag off (the default)
        using var workspace = TempWorkspace.Create();
        var map = await BuildProbeMap(workspace, on: false);

        // Then no map record carries a template property (Off maps stay byte-shaped as before this card)
        using var document = JsonDocument.Parse(await File.ReadAllTextAsync(map));
        Assert.Equal(1, document.RootElement.GetProperty("schemaVersion").GetInt32());
        foreach (var record in document.RootElement.GetProperty("records").EnumerateArray())
            Assert.False(record.TryGetProperty("template", out _), $"Off map record '{Text(record, "name")}' has a template field.");
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "On")]
    public async Task On_cli_map_ends_every_record_with_the_template_the_attribute_carried()
    {
        // Given a Probe module built with link-in-the-map on
        using var workspace = TempWorkspace.Create();
        var map = await BuildProbeMap(workspace, on: true);

        // Then schemaVersion stays 1 and template is the last property of every record
        using var document = JsonDocument.Parse(await File.ReadAllTextAsync(map));
        var records = document.RootElement.GetProperty("records").EnumerateArray().ToArray();
        Assert.Equal(1, document.RootElement.GetProperty("schemaVersion").GetInt32());
        foreach (var record in records)
            Assert.Equal("template", record.EnumerateObject().Last().Name);

        // And an avow record holds the attribute text, an endpoint record holds its attribute text, a step record holds ""
        Assert.Equal("ping {n: Int}", TemplateOf(records, "avow"));
        Assert.Equal("endpoint Probe : POST /probe", TemplateOf(records, "endpoint"));
        Assert.Equal("", TemplateOf(records, "step"));
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "On")]
    public async Task On_trace_prints_the_template_line_for_an_avow_and_an_endpoint()
    {
        // Given a Probe map written with the flag on
        using var workspace = TempWorkspace.Create();
        var map = await BuildProbeMap(workspace, on: true);

        // When Morgan traces the avow and the endpoint
        var avow = await PhraseCli.RunAsync("trace", "ping {n: Int}", "--map", map);
        var endpoint = await PhraseCli.RunAsync("trace", "Probe", "--map", map);

        // Then each prints a template line whose trimmed text is "template <text>"
        Assert.True(avow.ExitCode == 0, avow.Text);
        Assert.True(endpoint.ExitCode == 0, endpoint.Text);
        Assert.Contains(TemplateLines(avow.Stdout), line => line == "template ping {n: Int}");
        Assert.Contains(TemplateLines(endpoint.Stdout), line => line == "template endpoint Probe : POST /probe");
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    public async Task Trace_prints_the_template_text_the_map_holds()
    {
        // Given a planted map whose avow record carries a template no adapter would produce
        using var workspace = TempWorkspace.Create();
        var map = Plant(workspace, "planted template text {x: Int}");

        // When Morgan traces that record
        var trace = await PhraseCli.RunAsync("trace", "planted avow", "--map", map);

        // Then the printed line is the map's text, not a recomputed signature
        Assert.True(trace.ExitCode == 0, trace.Text);
        Assert.Contains(TemplateLines(trace.Stdout), line => line == "template planted template text {x: Int}");
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    public async Task A_map_without_a_template_field_still_traces_and_prints_no_template_line()
    {
        // Given a planted map written before this card: its record has no template property (card 172's planted maps look like this)
        using var workspace = TempWorkspace.Create();
        var map = Plant(workspace, template: null);
        var trace = await PhraseCli.RunAsync("trace", "planted avow", "--map", map);

        // Then trace exits 0, prints the record and no template line
        Assert.True(trace.ExitCode == 0, trace.Text);
        Assert.Contains("planted avow", trace.Stdout, StringComparison.Ordinal);
        Assert.Empty(TemplateLines(trace.Stdout));
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    public async Task A_record_whose_template_is_JSON_null_traces_as_an_empty_template()
    {
        // Card 166 and R166-3 (M4): a planted map whose record holds "template": null
        using var workspace = TempWorkspace.Create();
        var map = Plant(workspace, template: null, jsonNull: true);
        Assert.Contains("\"template\": null", await File.ReadAllTextAsync(map), StringComparison.Ordinal);
        var trace = await PhraseCli.RunAsync("trace", "planted avow", "--map", map);

        // Then trace exits 0, prints the record, no template line, and no exception text
        Assert.True(trace.ExitCode == 0, trace.Text);
        Assert.Contains("planted avow", trace.Stdout, StringComparison.Ordinal);
        Assert.Empty(TemplateLines(trace.Stdout));
        Assert.DoesNotContain("Unhandled exception", trace.Text, StringComparison.OrdinalIgnoreCase);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "Off")]
    public void Off_bench_scorer_still_reflects_on_AvowAttribute()
    {
        // Given the bench source, whose generated FindByRoute still has to work when the flag is off
        var bench = File.ReadAllText(RepoPaths.Find("tools", "Avowry.Bench", "Program.cs"));

        // Then the Off path still looks up AvowAttribute (the dual path keeps this until the flag is live)
        Assert.Contains("AvowAttribute", bench, StringComparison.Ordinal);
        Assert.Contains("GetCustomAttributes", bench, StringComparison.Ordinal);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    [Trait("Flag", "link-in-the-map")]
    public void The_bench_scorer_reads_the_candidates_map_when_it_builds_the_route_table()
    {
        // Given the bench source, whose raw-string outcome harness is the code the scorer generates
        var bench = File.ReadAllText(RepoPaths.Find("tools", "Avowry.Bench", "Program.cs"));

        // Then it reads the candidate build's source map and the template field (FindByRoute dual path)
        Assert.Contains(".avowrymap.json", bench, StringComparison.Ordinal);
        Assert.Contains("\"template\"", bench, StringComparison.Ordinal);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-1")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "On")]
    public void On_a_type_named_AvowAttribute_is_not_reserved()
    {
        // Pin of a61148e: On skips AvowAttribute in RequireNoReservedNames. Author's record is generated.
        const string source = """
            module M

            type AvowAttribute
              n: Int

            avow to "ping {n: Int}"
              native csharp
                return;
            """;
        var flags = FeatureFlags.Enable(FeatureFlags.LinkInTheMap);
        var output = AvowryCompiler.Compile(source, new CSharpProvider(flags), "M.avowry");
        var generated = string.Join("\n", output.Files.Values);

        Assert.Contains("record AvowAttribute", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("[Avow(", generated, StringComparison.Ordinal);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-3")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "Off")]
    public void Off_tasks_golden_and_orders_reference_still_carry_the_old_comment_shape()
    {
        // Pin: default Off goldens stay Off-shaped. Do not re-record them as On.
        var golden = File.ReadAllText(RepoPaths.Find("tests", "Avowry.Acceptance.Tests", "TasksDemoGeneratedCsharp.golden"));
        Assert.Contains(".avowry", golden, StringComparison.Ordinal);
        Assert.Contains("native csharp", golden, StringComparison.Ordinal);
        Assert.Contains("// When handled", golden, StringComparison.Ordinal);

        var reference = File.ReadAllText(RepoPaths.Find("reference", "csharp", "Orders.Specs", "CreateOrderSpecs.cs"));
        Assert.Contains(".avowry", reference, StringComparison.Ordinal);
        Assert.Contains("// When handled", reference, StringComparison.Ordinal);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-3")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "On")]
    public void On_tasks_demo_generated_csharp_has_no_source_file_or_step_copy_comments()
    {
        // Given the Tasks demo compiled with link-in-the-map on
        var source = File.ReadAllText(RepoPaths.Find("demo", "tasks", "Tasks.avowry"));
        var flags = FeatureFlags.Enable(FeatureFlags.LinkInTheMap);
        var output = AvowryCompiler.Compile(source, new CSharpProvider(flags), "Tasks.avowry");
        var generated = string.Join("\n", output.Files.Where(file => file.Key.EndsWith(".cs", StringComparison.Ordinal)).Select(file => file.Value));

        // Then D285 comment verdicts hold on the demo (headers lose source names; no step-copy comments)
        Assert.DoesNotContain(".avowry", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("native csharp", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("// When handled", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("// Given", generated, StringComparison.Ordinal);
        Assert.Contains("// Emitted by the Avowry C# provider.", generated, StringComparison.Ordinal);
        Assert.Contains("Generated code; do not edit.", generated, StringComparison.Ordinal);
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Criterion", "166-3")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "On")]
    public void On_orders_fixture_generated_csharp_has_no_source_file_or_step_copy_comments()
    {
        // Given the orders fixture compiled with link-in-the-map on
        var source = File.ReadAllText(RepoPaths.Find("tests", "Avowry.Acceptance.Tests", "Fixtures", "orders.avowry"));
        var flags = FeatureFlags.Enable(FeatureFlags.LinkInTheMap);
        var output = AvowryCompiler.Compile(source, new CSharpProvider(flags), "orders.avowry");
        var generated = string.Join("\n", output.Files.Where(file => file.Key.EndsWith(".cs", StringComparison.Ordinal)).Select(file => file.Value));

        // Then D285 comment verdicts hold on orders (the Off reference/csharp stays Off-shaped)
        Assert.DoesNotContain(".avowry", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("native csharp", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("// When handled", generated, StringComparison.Ordinal);
        Assert.DoesNotContain("// Given", generated, StringComparison.Ordinal);
    }

    private static CompilationOutput Compile(bool on)
    {
        var flags = on ? FeatureFlags.Enable(FeatureFlags.LinkInTheMap) : FeatureFlags.None;
        return AvowryCompiler.Compile(ProbeSource, new CSharpProvider(flags), "Probe.avowry");
    }

    private static async Task<string> BuildProbeMap(TempWorkspace workspace, bool on)
    {
        var source = Path.Combine(workspace.Root, "Probe.avowry");
        await File.WriteAllTextAsync(source, ProbeSource);
        var output = Path.Combine(workspace.Root, "out");
        var build = on
            ? await PhraseCli.RunAsync("build", source, "-o", output, "--enable", FeatureFlags.LinkInTheMap)
            : await PhraseCli.RunAsync("build", source, "-o", output);
        Assert.True(build.ExitCode == 0, build.Text);
        return Path.Combine(output, "Probe.avowrymap.json");
    }

    private static string TemplateOf(JsonElement[] records, string kind)
    {
        var record = Assert.Single(records, candidate => Text(candidate, "kind") == kind);
        return Text(record, "template");
    }

    private static string Text(JsonElement record, string name) =>
        record.TryGetProperty(name, out var value) && value.ValueKind == JsonValueKind.String
            ? value.GetString() ?? ""
            : "";

    private static string[] TemplateLines(string stdout) =>
        stdout.Replace("\r\n", "\n", StringComparison.Ordinal).Split('\n')
            .Select(line => line.Trim())
            .Where(line => line.StartsWith("template ", StringComparison.Ordinal))
            .ToArray();

    private const string PlantedGenerated = "// planted generated file\nnamespace Planted;\n";

    private static string Plant(TempWorkspace workspace, string? template, bool jsonNull = false)
    {
        var generated = Path.Combine(workspace.Root, "Gen", "Planted.cs");
        Directory.CreateDirectory(Path.GetDirectoryName(generated)!);
        File.WriteAllText(generated, PlantedGenerated);
        var record = new JsonObject
        {
            ["stepId"] = "plantedstepid",
            ["kind"] = "avow",
            ["name"] = "planted avow",
            ["sourceFile"] = "Planted.avowry",
            ["line"] = 1,
            ["endpoint"] = "Get",
            ["step"] = "planted",
            ["specLines"] = new JsonObject { ["first"] = 1, ["last"] = 2 },
            ["csFile"] = "Gen/Planted.cs",
            ["csMethod"] = "Planted.Run",
            ["csHash"] = Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes(PlantedGenerated))).ToLowerInvariant(),
        };
        if (jsonNull)
            record["template"] = null;
        else if (template is not null)
            record["template"] = template;
        var root = new JsonObject { ["schemaVersion"] = 1, ["buildId"] = "planted", ["records"] = new JsonArray { record } };
        var map = Path.Combine(workspace.Root, "Planted.avowrymap.json");
        File.WriteAllText(map, root.ToJsonString(new JsonSerializerOptions { WriteIndented = true }));
        return map;
    }
}
