namespace Avowry.Compiler;

/// <summary>
/// Named default-off features. The CLI reads AVOWRY_FEATURES and --enable NAME only through this class (D136).
/// </summary>
public sealed class FeatureFlags
{
    public const string LinkInTheMap = "link-in-the-map";

    private readonly HashSet<string> _enabled;

    private FeatureFlags(IEnumerable<string> names) =>
        _enabled = new HashSet<string>(names, StringComparer.Ordinal);

    public static FeatureFlags None { get; } = new([]);

    public static FeatureFlags Enable(params string[] names) => new(names);

    public bool IsEnabled(string name) => _enabled.Contains(name);

    public static FeatureFlags FromEnvironmentAndArgs(string[] args) =>
        FromEnvironmentAndArgs(args, Environment.GetEnvironmentVariable("AVOWRY_FEATURES"));

    public static FeatureFlags FromEnvironmentAndArgs(string[] args, string? features)
    {
        ArgumentNullException.ThrowIfNull(args);
        var names = new HashSet<string>(StringComparer.Ordinal);
        if (!string.IsNullOrWhiteSpace(features))
        {
            foreach (var name in features.Split(',', StringSplitOptions.TrimEntries | StringSplitOptions.RemoveEmptyEntries))
                names.Add(name);
        }

        for (var i = 0; i < args.Length; i++)
        {
            if (args[i] == "--enable" && i + 1 < args.Length)
                names.Add(args[++i]);
        }

        return new FeatureFlags(names);
    }

    /// <summary>Args with each --enable NAME pair removed, so ParseBuild can keep rejecting unknown dashed options.</summary>
    public static string[] WithoutEnable(string[] args)
    {
        ArgumentNullException.ThrowIfNull(args);
        var kept = new List<string>(args.Length);
        for (var i = 0; i < args.Length; i++)
        {
            if (args[i] == "--enable" && i + 1 < args.Length)
            {
                i++;
                continue;
            }

            kept.Add(args[i]);
        }

        return [.. kept];
    }
}
