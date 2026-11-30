# Torus + CHEM 8C on Windows (EvanPC)

Runs the same Docker Compose stack as `server/docker-compose.yml`, on Windows,
reachable only over Tailscale. Linux/Josh's setup is untouched: this folder and
`server/docker-compose.windows.yml` are the only Windows pieces.

**Two commands get you a working Student login:** `start.ps1` (boots Torus),
then `seed-local.ps1` (loads CHEM 8C and creates the accounts). Logins do not
exist until the seed has run.

## One-time prerequisites

1. In an **elevated** PowerShell: `powershell -ExecutionPolicy Bypass -File server\windows\install-prereqs.ps1` (WSL 2 + Docker Desktop), then reboot.
2. Open Docker Desktop once and sign in / accept the terms.
3. Tailscale connected, with **HTTPS certificates enabled** for the tailnet (admin console > DNS > HTTPS Certificates). `tailscale serve` needs it.

## 1. Start Torus

```powershell
powershell -ExecutionPolicy Bypass -File server\windows\start.ps1
```

First run: writes `server\.env.local` (fresh secrets, gitignored), builds the
image (20-30 min), creates the database, boots Torus, and runs
`tailscale serve` so it is on
`https://evanpc.<tailnet>.ts.net:10443/` for tailnet devices only (for this PC:
`https://evanpc.taile919c2.ts.net:10443/`). The script prints the exact URL;
it is also the `HOST` and `PORT` lines of `server\.env.local`. Port 10443 is
the default of `make-env.ps1 -Port` (10000 is taken by another service here).
Re-running is safe. `-Rebuild` rebuilds the image.

## 2. Seed CHEM 8C and the accounts (once)

```powershell
powershell -ExecutionPolicy Bypass -File server\windows\seed-local.ps1
```

Downloads the OpenStax *Organic Chemistry* source and exercises, builds the
textbook project, builds every question bank (RDKit, in a Linux container:
Windows Application Control blocks rdkit on the host), pushes them with
`question-banks/torus_push.py --local`, publishes, makes a CHEM 8C template and
one section, and enrolls the two accounts below. Safe to re-run. `-SkipBanks`
skips the question banks. `-Chapters 20` builds only that chapter into a
separate folder as a smoke test; it still creates the project, so use it only
on a fresh database.

## Accounts

Sign in at `https://<host>:10443/users/log_in` (students and instructors).

| Role | Email | Password |
|---|---|---|
| Student | `student@chem8c.test` | `STUDENT_PASSWORD` in `server\.env.local` |
| Instructor | `instructor@chem8c.test` | `INSTRUCTOR_PASSWORD` in `server\.env.local` |
| Admin (authoring, `/authors/log_in`) | `admin@chem8c.test` | `ADMIN_PASSWORD` in `server\.env.local` |

Passwords are generated per machine and never committed. To print one:
`(Select-String -Path server\.env.local -Pattern '^STUDENT_PASSWORD=').Line`.
An account that already existed keeps its old password; the seed never changes it.

The student lands on the CHEM 8C section ("CHEM 8C: Organic Chemistry III");
the instructor can open it from the instructor workspace.

## Files

| File | Purpose |
|---|---|
| `install-prereqs.ps1` | WSL 2, Docker Desktop (elevated, reboot after) |
| `make-env.ps1` | Writes `server\.env.local` with generated secrets (refuses to overwrite). `.env.local.example` shows its shape |
| `start.ps1` | Build, boot, health check, `tailscale serve` |
| `tailscale-serve.ps1` | Tailnet-only proxy on one port (`-Off` removes it). Never touches other serve entries, never uses Funnel |
| `seed-local.ps1`, `seed_local.py`, `torus_local.exs` | Local-Docker seeding (textbook, banks, publish, template, section, accounts) |
| `Dockerfile.qb-builder` | Linux image with RDKit that builds the question banks |
| `common.ps1` | Shared helpers |

## Notes

- Everything listens on `127.0.0.1` (app `:8507`, media storage `:8508`). Postgres publishes no port.
- Data lives in Docker named volumes `torus_pgdata` and `torus_s3data`. `docker compose ... down` keeps it; `down -v` wipes it (delete `.env.local` too, since Postgres keeps the old password).
- Open Torus through the tailnet URL, not `localhost`: Phoenix checks the page's origin against `HOST`, and LiveView sockets are refused otherwise.
- `server/windows/.cache/` (venv, logs) is gitignored. The OpenStax download and textbook build live in `C:\tc`, a short path, because the build nests deeper than Windows' 260-character limit. Set `TORUS_COURSES_CACHE` to move it.
- After a reboot, re-run `start.ps1`; the data volumes persist. A seed interrupted by a reboot can simply be re-run.
- The repo is private: `question-banks/` holds answer keys. Don't make it public or commit `.env.local`.
