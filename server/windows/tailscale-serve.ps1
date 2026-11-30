# Expose the local Torus on the tailnet only (never Funnel / public internet).
#
#     powershell -File server\windows\tailscale-serve.ps1          # set up
#     powershell -File server\windows\tailscale-serve.ps1 -Off     # remove just Torus's entries
#
# Torus itself listens on 127.0.0.1 only (docker-compose.yml). This maps, on
# the tailnet name from .env.local (HOST/PORT, default :10443):
#     /             -> app      127.0.0.1:8507
#     /torus-media  -> storage  127.0.0.1:8508/torus-media
# It touches only that one HTTPS port. This PC's other serve entries (T3 Code
# on :8443, etc.) are left alone: it never runs `tailscale serve reset`.
param([switch]$Off)
. (Join-Path $PSScriptRoot 'common.ps1')

$port = [int](Get-EnvValue 'PORT')
$hostName = Get-EnvValue 'HOST'

if ($Off) {
    & $script:Tailscale serve --https=$port off
    Write-Host "Removed tailscale serve for :$port."
    return
}

# Right after a reboot Tailscale reports NoState for a while; wait for it.
$state = ''
for ($i = 0; $i -lt 24; $i++) {
    $state = (& $script:Tailscale status --json | ConvertFrom-Json).BackendState
    if ($state -eq 'Running') { break }
    Start-Sleep 5
}
if ($state -ne 'Running') { throw "Tailscale is not running (state: $state)." }

# Refuse to hijack a port that something else on this PC already serves.
$status = (& $script:Tailscale serve status --json | ConvertFrom-Json)
$key = "${hostName}:$port"
$existing = $status.Web.$key
if ($existing) {
    $targets = @($existing.Handlers.PSObject.Properties | ForEach-Object { $_.Value.Proxy })
    $ours = $targets | Where-Object { $_ -like 'http://127.0.0.1:8507*' -or $_ -like 'http://127.0.0.1:8508*' }
    if (-not $ours) {
        throw "Port $port on $hostName is already served by something else ($($targets -join ', ')). Re-run make-env.ps1 with another -Port (and delete .env.local first), or free the port."
    }
}

& $script:Tailscale serve --bg --https=$port http://127.0.0.1:8507
if ($LASTEXITCODE -ne 0) { throw 'tailscale serve (app) failed' }
& $script:Tailscale serve --bg --https=$port --set-path /torus-media http://127.0.0.1:8508/torus-media
if ($LASTEXITCODE -ne 0) { throw 'tailscale serve (media) failed' }

Write-Host "Torus is on the tailnet at https://${hostName}:$port/ (tailnet only)."
& $script:Tailscale serve status
