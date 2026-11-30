# Seed the local Docker Torus with the CHEM 8C textbook, question banks,
# a template, one course section, and an Instructor and a Student account.
#
#     powershell -ExecutionPolicy Bypass -File server\windows\seed-local.ps1
#     ... -Chapters 20        only textbook chapter 20 (a quick smoke test)
#     ... -SkipBanks          textbook and accounts only
#
# Needs start.ps1 to have run (the app must be healthy). Safe to re-run. The
# first run downloads the OpenStax book and ~8,000 exercises and builds every
# question bank with RDKit, so it takes a while.
param([string]$Chapters, [switch]$SkipBanks)
. (Join-Path $PSScriptRoot 'common.ps1')

Wait-Docker
$venv = Join-Path $script:WinDir '.cache\venv'
$py = Join-Path $venv 'Scripts\python.exe'
if (-not (Test-Path $py)) {
    Write-Host '== python venv (rdkit, pillow)'
    New-Item -ItemType Directory -Force (Split-Path $venv) | Out-Null
    python -m venv $venv
    & $py -m pip install -q pillow rdkit
}

docker inspect -f '{{.State.Health.Status}}' torus-app-1 *> $null
if ($LASTEXITCODE -ne 0) { throw 'The app container is not running. Run start.ps1 first.' }

$argv = @((Join-Path $PSScriptRoot 'seed_local.py'))
if ($Chapters)  { $argv += @('--chapters', $Chapters) }
if ($SkipBanks) { $argv += '--skip-banks' }
$env:PYTHONUTF8 = '1'
& $py @argv
if ($LASTEXITCODE -ne 0) { throw "seed_local.py failed ($LASTEXITCODE)" }
