$ErrorActionPreference = 'Stop'

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$bkDir = (Resolve-Path $scriptDir).Path
$debugDir = Split-Path -Parent $bkDir
$sourceDir = Join-Path $bkDir '更新テスト'
$targetDir = Join-Path $debugDir '更新テスト'

if (-not (Test-Path -LiteralPath $sourceDir)) {
    throw "復元元が見つかりません: $sourceDir"
}

$resolvedDebugDir = (Resolve-Path $debugDir).Path
$resolvedSourceDir = (Resolve-Path $sourceDir).Path
$resolvedTargetDir = [System.IO.Path]::GetFullPath($targetDir)

if (-not $resolvedTargetDir.StartsWith($resolvedDebugDir, [System.StringComparison]::OrdinalIgnoreCase)) {
    throw "復元先がワークスペース外です: $resolvedTargetDir"
}

if (Test-Path -LiteralPath $targetDir) {
    Remove-Item -LiteralPath $targetDir -Recurse -Force
}

Copy-Item -LiteralPath $resolvedSourceDir -Destination $targetDir -Recurse -Force

Get-ChildItem -Path $debugDir -Recurse -Directory -Filter '__pycache__' | Remove-Item -Recurse -Force

Write-Host "復元しました: $targetDir"
