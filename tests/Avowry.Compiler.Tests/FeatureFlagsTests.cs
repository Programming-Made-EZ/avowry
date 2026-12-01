using Avowry.Compiler;

namespace Avowry.Compiler.Tests;

public class FeatureFlagsTests
{
    [Fact]
    [Trait("Slice", "166")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "Off")]
    public void Nothing_is_enabled_by_default()
    {
        // Given no --enable argument and no AVOWRY_FEATURES value
        var flags = FeatureFlags.FromEnvironmentAndArgs(["build", "Probe.avowry", "-o", "out"], features: null);

        // Then the link-in-the-map flag stays off
        Assert.False(flags.IsEnabled(FeatureFlags.LinkInTheMap));
        Assert.False(FeatureFlags.None.IsEnabled(FeatureFlags.LinkInTheMap));
    }

    [Fact]
    [Trait("Slice", "166")]
    [Trait("Flag", "link-in-the-map")]
    [Trait("State", "On")]
    public void Enable_and_the_cli_option_and_the_env_list_turn_the_named_flag_on()
    {
        // Given --enable, a comma list, or Enable()
        var fromArgs = FeatureFlags.FromEnvironmentAndArgs(["build", "--enable", FeatureFlags.LinkInTheMap, "Probe.avowry", "-o", "out"], features: null);
        var fromEnv = FeatureFlags.FromEnvironmentAndArgs(["build", "Probe.avowry", "-o", "out"], features: "other, link-in-the-map");
        var fromEnable = FeatureFlags.Enable(FeatureFlags.LinkInTheMap);

        // Then the named flag is on in each case, and an unknown name is not
        Assert.True(fromArgs.IsEnabled(FeatureFlags.LinkInTheMap));
        Assert.True(fromEnv.IsEnabled(FeatureFlags.LinkInTheMap));
        Assert.True(fromEnable.IsEnabled(FeatureFlags.LinkInTheMap));
        Assert.False(fromEnv.IsEnabled("unknown"));
    }

    [Fact]
    [Trait("Slice", "166")]
    public void WithoutEnable_drops_each_enable_pair_and_keeps_the_build_args()
    {
        // Given a build line that also names a flag
        var stripped = FeatureFlags.WithoutEnable(["build", "--enable", FeatureFlags.LinkInTheMap, "Probe.avowry", "-o", "out"]);

        // Then ParseBuild still sees the file and the output
        Assert.Equal(["build", "Probe.avowry", "-o", "out"], stripped);
    }
}
