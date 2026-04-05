using System.Diagnostics;
using System.Text.Json;

namespace MyApp;

public sealed class MainForm : Form
{
    private const string DefaultVersion = "1.0.0";

    private readonly Label _versionLabel;
    private readonly Label _manifestLabel;
    private readonly TextBox _notesBox;

    private string AppDir => AppContext.BaseDirectory;
    private string ManifestPath => Path.Combine(AppDir, "sample-server", "manifest.json");
    private string VersionPath => Path.Combine(AppDir, "app.version");
    private string AppExePath => Application.ExecutablePath;

    public MainForm()
    {
        Text = "MyApp";
        StartPosition = FormStartPosition.CenterScreen;
        Width = 620;
        Height = 360;

        var menu = new MenuStrip();
        var updateMenu = new ToolStripMenuItem("更新");
        var checkItem = new ToolStripMenuItem("更新を確認");
        var runItem = new ToolStripMenuItem("更新を実行");
        var exitItem = new ToolStripMenuItem("終了");

        checkItem.Click += async (_, _) => await CheckUpdateAsync();
        runItem.Click += async (_, _) => await RunUpdateAsync();
        exitItem.Click += (_, _) => Close();

        updateMenu.DropDownItems.Add(checkItem);
        updateMenu.DropDownItems.Add(runItem);
        updateMenu.DropDownItems.Add(new ToolStripSeparator());
        updateMenu.DropDownItems.Add(exitItem);
        menu.Items.Add(updateMenu);
        MainMenuStrip = menu;
        Controls.Add(menu);

        _versionLabel = new Label
        {
            Left = 24,
            Top = 52,
            Width = 560,
            Height = 32,
            Font = new Font("Segoe UI", 16, FontStyle.Bold),
        };
        Controls.Add(_versionLabel);

        _manifestLabel = new Label
        {
            Left = 24,
            Top = 92,
            Width = 560,
            Height = 48,
            Font = new Font("Segoe UI", 10, FontStyle.Regular),
        };
        Controls.Add(_manifestLabel);

        _notesBox = new TextBox
        {
            Left = 24,
            Top = 148,
            Width = 560,
            Height = 120,
            Multiline = true,
            ReadOnly = true,
            ScrollBars = ScrollBars.Vertical,
        };
        Controls.Add(_notesBox);

        var button = new Button
        {
            Left = 24,
            Top = 282,
            Width = 160,
            Text = "更新を確認",
        };
        button.Click += async (_, _) => await CheckUpdateAsync();
        Controls.Add(button);

        Load += async (_, _) => await RefreshUiAsync();
    }

    private async Task RefreshUiAsync()
    {
        var currentVersion = GetCurrentVersion();
        _versionLabel.Text = $"Current version: {currentVersion}";
        _manifestLabel.Text = $"Manifest: {ManifestPath}";
        _notesBox.Text = await ReadReleaseNotesAsync();
        Text = $"MyApp {currentVersion}";
    }

    private string GetCurrentVersion()
    {
        if (!File.Exists(VersionPath))
        {
            return DefaultVersion;
        }

        var text = File.ReadAllText(VersionPath).Trim();
        return string.IsNullOrWhiteSpace(text) ? DefaultVersion : text;
    }

    private async Task<string> ReadReleaseNotesAsync()
    {
        var manifest = await LoadManifestAsync();
        return manifest?.ReleaseNotes ?? "No release notes.";
    }

    private async Task<UpdateManifest?> LoadManifestAsync()
    {
        if (!File.Exists(ManifestPath))
        {
            return null;
        }

        var json = await File.ReadAllTextAsync(ManifestPath);
        return JsonSerializer.Deserialize<UpdateManifest>(json);
    }

    private static int CompareVersions(string left, string right)
    {
        return Version.Parse(left).CompareTo(Version.Parse(right));
    }

    private async Task CheckUpdateAsync()
    {
        var manifest = await LoadManifestAsync();
        if (manifest is null)
        {
            MessageBox.Show("manifest を読み込めませんでした。");
            return;
        }

        var currentVersion = GetCurrentVersion();
        if (CompareVersions(currentVersion, manifest.LatestVersion) >= 0)
        {
            MessageBox.Show("すでに最新です。");
            return;
        }

        var result = MessageBox.Show(
            $"更新可能です。\n\nCurrent: {currentVersion}\nLatest: {manifest.LatestVersion}\n\n{manifest.ReleaseNotes}\n\n更新しますか？",
            "更新確認",
            MessageBoxButtons.YesNo,
            MessageBoxIcon.Information);

        if (result == DialogResult.Yes)
        {
            await RunUpdateAsync();
        }
    }

    private async Task RunUpdateAsync()
    {
        var manifest = await LoadManifestAsync();
        if (manifest is null)
        {
            MessageBox.Show("manifest を読み込めませんでした。");
            return;
        }

        var currentVersion = GetCurrentVersion();
        if (CompareVersions(currentVersion, manifest.LatestVersion) >= 0)
        {
            MessageBox.Show("すでに最新です。");
            return;
        }

        var updaterPath = Path.Combine(AppDir, "Updater.exe");
        if (!File.Exists(updaterPath))
        {
            MessageBox.Show($"Updater.exe が見つかりません。\n{updaterPath}");
            return;
        }

        var packageDir = Path.GetFullPath(Path.Combine(Path.GetDirectoryName(ManifestPath)!, manifest.PackageDirectory));
        if (!Directory.Exists(packageDir))
        {
            MessageBox.Show($"packageDirectory が見つかりません。\n{packageDir}");
            return;
        }

        var psi = new ProcessStartInfo
        {
            FileName = updaterPath,
            Arguments = $"\"{AppDir}\" \"{packageDir}\" \"{AppExePath}\"",
            UseShellExecute = false,
            CreateNoWindow = true,
        };

        Process.Start(psi);
        Close();
    }
}
