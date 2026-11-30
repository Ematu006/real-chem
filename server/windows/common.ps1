# Shared helpers, dot-sourced by the other scripts in this folder.

$ErrorActionPreference = 'Stop'
$script:WinDir    = $PSScriptRoot
$script:ServerDir = Split-Path $PSScriptRoot -Parent
$script:RepoDir   = Split-Path $script:ServerDir -Parent
$script:EnvFile   = Join-Path $script:ServerDir '.env.local'
$script:Tailscale = 'C:\Program Files\Tailscale\tailscale.exe'
$script:DockerBin = 'C:\Program Files\Docker\Docker\resources\bin'

# Docker Desktop's CLI is not on PATH until the next login after install.
if (-not (Get-Command docker -ErrorAction SilentlyContinue) -and (Test-Path $script:DockerBin)) {
    $env:PATH = "$script:DockerBin;$env:PATH"
}

# True if the command succeeds. Runs through cmd so a native command's stderr
# (e.g. "cannot connect to the daemon") cannot become a terminating PowerShell error.
function Test-Native([string]$CommandLine) {
    cmd /c "$CommandLine >nul 2>&1"
    return ($LASTEXITCODE -eq 0)
}

function Test-Docker { return (Test-Native 'docker info') }

# Start Docker Desktop if the engine is not answering; wait up to $TimeoutSec.
function Wait-Docker([int]$TimeoutSec = 240) {
    if (Test-Docker) { return }
    $exe = 'C:\Program Files\Docker\Docker\Docker Desktop.exe'
    if (-not (Test-Path $exe)) { throw 'Docker Desktop is not installed. Run install-prereqs.ps1 (elevated) and reboot.' }
    Write-Host 'Starting Docker Desktop...'
    Start-Process $exe
    $deadline = (Get-Date).AddSeconds($TimeoutSec)
    while ((Get-Date) -lt $deadline) {
        Start-Sleep 5
        if (Test-Docker) { return }
    }
    throw "Docker engine did not come up within $TimeoutSec s. If Windows has not been rebooted since install-prereqs.ps1, reboot, open Docker Desktop once, and retry."
}

# docker compose with the Linux file plus the Windows override, from server\.
function Invoke-Compose {
    Push-Location $script:ServerDir
    # compose writes progress to stderr; the exit code below is what matters.
    $ErrorActionPreference = 'Continue'
    try {
        & docker compose -f docker-compose.yml -f docker-compose.windows.yml @args
        if ($LASTEXITCODE -ne 0) { throw "docker compose $($args -join ' ') failed ($LASTEXITCODE)" }
    } finally { Pop-Location }
}

# Value of KEY in server\.env.local (the file is KEY=value lines).
function Get-EnvValue([string]$Key) {
    if (-not (Test-Path $script:EnvFile)) { throw "$script:EnvFile is missing; run make-env.ps1." }
    foreach ($line in Get-Content $script:EnvFile) {
        if ($line -match "^$Key=(.*)$") { return $Matches[1].Trim() }
    }
    return $null
}
