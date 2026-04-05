using System.Diagnostics;

namespace Updater;

internal static class Program
{
    private static int Main(string[] args)
    {
        if (args.Length < 3)
        {
            Console.Error.WriteLine("Usage: Updater.exe <appDir> <packageDir> <appExePath>");
            return 1;
        }

        var appDir = Path.GetFullPath(args[0]);
        var packageDir = Path.GetFullPath(args[1]);
        var appExePath = Path.GetFullPath(args[2]);

        if (!Directory.Exists(appDir))
        {
            Console.Error.WriteLine($"App dir not found: {appDir}");
            return 1;
        }

        if (!Directory.Exists(packageDir))
        {
            Console.Error.WriteLine($"Package dir not found: {packageDir}");
            return 1;
        }

        try
        {
            CopyDirectory(packageDir, appDir);
        }
        catch (Exception ex)
        {
            Console.Error.WriteLine(ex.Message);
            return 1;
        }

        Process.Start(new ProcessStartInfo
        {
            FileName = appExePath,
            WorkingDirectory = appDir,
            UseShellExecute = false,
        });

        return 0;
    }

    private static void CopyDirectory(string sourceDir, string targetDir)
    {
        foreach (var sourceFile in Directory.GetFiles(sourceDir, "*", SearchOption.AllDirectories))
        {
            var relativePath = Path.GetRelativePath(sourceDir, sourceFile);
            var targetFile = Path.Combine(targetDir, relativePath);
            Directory.CreateDirectory(Path.GetDirectoryName(targetFile)!);
            File.Copy(sourceFile, targetFile, true);
        }
    }
}
