$ErrorActionPreference = 'Stop'
$target = Join-Path $HOME '.config/git/guard-hooks'
$current = git config --global --get core.hooksPath
$normalized = $target.Replace('\', '/')
if ($current -and $current.Replace('\', '/') -ne $normalized) {
    throw "Existing global hooksPath requires manual integration: $current"
}
New-Item -ItemType Directory -Force $target | Out-Null
Copy-Item (Join-Path $PSScriptRoot '../git-hooks/*') $target -Force
git config --global core.hooksPath $normalized
if ($LASTEXITCODE -ne 0) { throw 'Could not configure Git hooksPath' }
