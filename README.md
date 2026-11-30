<img src="assets/icon.svg" width="64" height="64" alt="">

# Real Chem

One repo with everything needed to build and run the CHEM 8C course on OLI Torus:
the Torus platform itself plus Josh Hartman's course code.

> **Private:** `question-banks/` holds homework and exam questions with their answer keys.
> Do not make this repo public.

## Layout

| Folder | From | What it is |
|---|---|---|
| [`oli-torus/`](oli-torus/README.md) | [Simon-Initiative/oli-torus](https://github.com/Simon-Initiative/oli-torus) at **v0.34.3** (the release torus.cloudcore-ai.cc runs), unmodified, MIT licensed | The courseware platform (Elixir/Phoenix + React). |
| [`question-banks/`](question-banks/README.md) | joshthechemist/chem8c-torus @ `f5516b8` | Python builders for practice, homework and exam questions (RDKit structures), QTI export, `torus_push.py`. |
| [`textbook/`](textbook/README.md) | same | OpenStax *Organic Chemistry* CNXML → Torus project importer. |
| [`server/`](server/README.md) | same | Docker Compose deployment. `server/Dockerfile.v0.34` is upstream's Dockerfile moved to Debian 12 (the stock one no longer builds). `server/mojave/` is the public copy. |
| [`docs/PROJECT-OVERVIEW.md`](docs/PROJECT-OVERVIEW.md) | ours | **Start here:** the whole project explained (pipeline, our Torus additions, config, deployment). |
| [`COURSE-README.md`](COURSE-README.md) | same | Josh's original README: how the course is put together. |

## Changes made while combining

- `server/docker-compose.yml` now builds from `../oli-torus` with `../server/Dockerfile.v0.34`,
  so `docker compose build` works from a fresh clone of this repo (it pointed at a `deploy/` folder that only exists on Josh's machine).
- `.gitignore` keeps `*.example.env` files and ignores Torus build output (`_build/`, `deps/`, `node_modules/`).

## Remotes

- `josh` = joshthechemist/chem8c-torus. Fetch only; pushing is disabled. Josh asked for changes as issues or pull requests, not pushes to main.

## Known gaps (from Josh's repo)

- `server/mojave/` scripts still assume Josh's `~/mirror/apps/Torus/deploy/` paths.
- `torus_push.py` needs SSH access to Josh's server (`josh@mojave`).
- No homework builder for ch27; no ch28 or ch29.
