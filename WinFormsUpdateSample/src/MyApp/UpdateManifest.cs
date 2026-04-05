using System.Text.Json.Serialization;

namespace MyApp;

public sealed class UpdateManifest
{
    [JsonPropertyName("latestVersion")]
    public string LatestVersion { get; set; } = "";

    [JsonPropertyName("packageDirectory")]
    public string PackageDirectory { get; set; } = "";

    [JsonPropertyName("releaseNotes")]
    public string ReleaseNotes { get; set; } = "";
}
