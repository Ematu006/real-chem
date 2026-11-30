# Run elevated. Installs what the local Torus stack needs on Windows:
# WSL 2 (Virtual Machine Platform + WSL features, WSL package) and Docker Desktop.
# A reboot is needed afterwards before Docker Desktop can start.
$ErrorActionPreference = 'Continue'
$log = Join-Path $PSScriptRoot 'install-prereqs.log'
Start-Transcript -Path $log -Force | Out-Null

dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart

winget install --id Microsoft.WSL -e --accept-source-agreements --accept-package-agreements --silent
winget install --id Docker.DockerDesktop -e --accept-source-agreements --accept-package-agreements --silent

# Docker Desktop's docker-users group, so the non-admin account can use it.
try { Add-LocalGroupMember -Group 'docker-users' -Member $env:USERNAME -ErrorAction Stop } catch { Write-Output "docker-users: $($_.Exception.Message)" }

Write-Output 'DONE - reboot Windows, then start Docker Desktop once.'
Stop-Transcript | Out-Null
