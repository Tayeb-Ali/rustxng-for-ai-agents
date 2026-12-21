# RustXNG for AI Agents - Windows installer wrapper.
# Downloads the single-file Python installer (templates are embedded as a
# fallback) and runs it. Review install.py before running if you prefer.
#
#   powershell -ExecutionPolicy Bypass -File .\install.ps1 -Agents opencode,cursor -Verify
#   irm https://raw.githubusercontent.com/Tayeb-Ali/rustxng-for-ai-agents/main/install.ps1 | iex
param(
  [string]$Agents = "all",
  [ValidateSet("standard", "clean", "full")][string]$Profile = "standard",
  [switch]$DryRun,
  [switch]$Verify,
  [switch]$Status,
  [switch]$Uninstall,
  [string]$Binary
)

$ErrorActionPreference = "Stop"
$Url = "https://raw.githubusercontent.com/Tayeb-Ali/rustxng-for-ai-agents/main/install.py"
$Work = Join-Path $env:TEMP "rustxng-agents-setup"
New-Item -ItemType Directory -Force -Path $Work | Out-Null
$Installer = Join-Path $Work "install.py"

if (-not (Test-Path $Installer) -or $DryRun) {
  Write-Host "Downloading installer -> $Installer"
  Invoke-WebRequest -Uri $Url -OutFile $Installer
}

$Python = $null
foreach ($cmd in @(@("py", "-3"), @("python"), @("python3"))) {
  if (Get-Command $cmd[0] -ErrorAction SilentlyContinue) { $Python = $cmd; break }
}
if (-not $Python) {
  throw "Python 3.10+ not found. Install it from https://www.python.org/downloads/ and re-run."
}

$PyArgs = @($Installer, "--agents", $Agents, "--profile", $Profile)
if ($DryRun)    { $PyArgs += "--dry-run" }
if ($Verify)    { $PyArgs += "--verify" }
if ($Status)    { $PyArgs += "--status" }
if ($Uninstall) { $PyArgs += "--uninstall" }
if ($Binary)    { $PyArgs += "--binary", $Binary }

& $Python[0] @($Python[1..($Python.Length - 1)] + $PyArgs)
exit $LASTEXITCODE
