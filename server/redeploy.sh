#!/usr/bin/env bash
# Build Torus at the pinned upstream ref and (re)start it. Run as josh on
# cloudcoresolutions, after install-root.sh:
#
#     cd ~/mirror/apps/Torus/deploy
#     ./redeploy.sh             # the ref in TORUS_REF
#     ./redeploy.sh v0.35.0     # another tag or commit, without changing TORUS_REF
#
# In order:
#   1. checks docker and /etc/torus.env are usable;
#   2. clones ../oli-torus if missing, refuses if it has local changes, and
#      checks out the ref detached;
#   3. builds the app image (the first build takes 20-30 minutes);
#   4. starts postgres and storage, waits for postgres to be healthy;
#   5. runs Oli.Release.setup -- creates the database if missing, migrates,
#      seeds; every part is idempotent, so this is also the upgrade path;
#   6. starts the app (storage-init runs first and creates the buckets);
#   7. waits for http://127.0.0.1:8507/healthz.
# Running containers are replaced only at step 6; a failed build changes nothing.

set -euo pipefail
cd "$(dirname "$0")"

SRC=../oli-torus
REPO=https://github.com/Simon-Initiative/oli-torus.git
REF="${1:-$(tr -d '[:space:]' < TORUS_REF)}"

if ! docker info >/dev/null 2>&1; then
    echo "ERROR: cannot reach docker. After install-root.sh, log in again so the docker group applies." >&2
    exit 1
fi
if [ ! -r /etc/torus.env ]; then
    echo "ERROR: /etc/torus.env is missing or unreadable. See README.md, Install." >&2
    exit 1
fi

echo "== source: $REF"
if [ ! -d "$SRC/.git" ]; then
    git clone --filter=blob:none "$REPO" "$SRC"
fi
if ! git -C "$SRC" diff --quiet HEAD --; then
    echo "ERROR: $SRC has local changes; commit or discard them first." >&2
    exit 1
fi
git -C "$SRC" fetch --quiet --tags --force origin
git -C "$SRC" -c advice.detachedHead=false checkout --quiet --detach "$REF"
TORUS_SHA="$(git -C "$SRC" rev-parse HEAD)"
export TORUS_SHA
echo "   $(git -C "$SRC" log -1 --format='%h %cs %s')"

echo "== build"
docker compose build app

echo "== postgres and storage"
docker compose up -d --wait postgres storage

echo "== database: create, migrate, seed"
docker compose run --rm --no-deps app bin/oli eval "Oli.Release.setup()"

echo "== app"
docker compose up -d app

echo "== health"
for _ in $(seq 1 60); do
    if curl -fsS -o /dev/null http://127.0.0.1:8507/healthz; then
        echo "   up: https://cloudcoresolutions.tail57db3f.ts.net:10000/ ($TORUS_SHA)"
        exit 0
    fi
    sleep 5
done
echo "ERROR: no healthy answer from 127.0.0.1:8507 after 5 minutes." >&2
docker compose ps
docker compose logs --tail 80 app
exit 1
