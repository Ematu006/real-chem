# One command: make secrets (first run), build, boot Torus on Windows, publish
# it on the tailnet. Safe to re-run; it also upgrades the database.
#
#     powershell -ExecutionPolicy Bypass -File server\windows\start.ps1
#     ... -Rebuild      rebuild the app image (first build takes 20-30 minutes)
#     ... -NoServe      skip tailscale serve
#
# Then seed the CHEM 8C course and the accounts once with seed-local.ps1.
param([switch]$Rebuild, [switch]$NoServe)
. (Join-Path $PSScriptRoot 'common.ps1')

Wait-Docker
if (-not (Test-Path $script:EnvFile)) {
    & (Join-Path $PSScriptRoot 'make-env.ps1')
}

$sha = $null
if (Get-Command git -ErrorAction SilentlyContinue) {
    $sha = (cmd /c "git -C `"$script:RepoDir`" rev-parse --short HEAD 2>nul")
}
$env:TORUS_SHA = if ($sha) { "$sha" } else { 'unknown' }

if ($Rebuild -or -not (Test-Native 'docker image inspect torus-app:local')) {
    Write-Host '== build (first time: 20-30 minutes)'
    Invoke-Compose build app
}

Write-Host '== postgres and storage'
Invoke-Compose up -d --wait postgres storage

Write-Host '== database: create, migrate, seed'
Invoke-Compose run --rm --no-deps app bin/oli eval 'Oli.Release.setup()'

Write-Host '== app'
Invoke-Compose up -d app

Write-Host '== health'
$ok = $false
for ($i = 0; $i -lt 60; $i++) {
    try {
        $r = Invoke-WebRequest -UseBasicParsing -TimeoutSec 5 http://127.0.0.1:8507/healthz
        if ($r.StatusCode -eq 200) { $ok = $true; break }
    } catch { }
    Start-Sleep 5
}
if (-not $ok) {
    Invoke-Compose ps
    Invoke-Compose logs --tail 80 app
    throw 'No healthy answer from http://127.0.0.1:8507/healthz after 5 minutes.'
}

if (-not $NoServe) { & (Join-Path $PSScriptRoot 'tailscale-serve.ps1') }

$hostName = Get-EnvValue 'HOST'; $port = Get-EnvValue 'PORT'
Write-Host ''
Write-Host "Torus is up: https://${hostName}:$port/  (tailnet only; local health: http://127.0.0.1:8507/healthz)"
