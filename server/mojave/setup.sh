#!/usr/bin/env bash
# Prepare mojave for Torus. Run on mojave as josh; needs no sudo (josh is the
# only member of mojave's docker group). Safe to re-run.
#
#     bash ~/mirror/apps/Torus/deploy/mojave/setup.sh
#
#   1. checks docker and the compose plugin (~/.docker/cli-plugins: mojave's
#      Docker came from Ubuntu without docker-compose-v2);
#   2. writes deploy/.env, which makes every `docker compose` in deploy/ use
#      this server's compose file and secrets;
#   3. creates the data directories, owned by the images' service users --
#      done from a root container, since josh cannot chown.

set -euo pipefail
DEPLOY="$(cd "$(dirname "$0")/.." && pwd)"
STORAGE=/home/josh/storage/torus
PG_IMAGE=pgvector/pgvector:0.8.7-pg18-trixie

echo "== 1. docker"
docker info >/dev/null
docker compose version

echo "== 2. $DEPLOY/.env"
if [ -e "$DEPLOY/.env" ]; then
    echo "   exists; left alone"
else
    cat > "$DEPLOY/.env" <<'ENV'
# mojave only -- not mirrored. Makes `docker compose` here use mojave's files.
COMPOSE_FILE=docker-compose.yml:mojave/docker-compose.mojave.yml
TORUS_ENV_FILE=/home/josh/storage/torus/torus.env
ENV
    echo "   written"
fi

echo "== 3. data directories under $STORAGE"
mkdir -p "$STORAGE"
chmod 750 "$STORAGE"
# Same owners and modes as install-root.sh on cloudcoresolutions:
# Postgres 999 (700), RustFS 10001 (750).
docker run --rm --user 0 --entrypoint sh -v "$STORAGE:/t" "$PG_IMAGE" -c '
    install -d -o 999 -g 999 -m 700 /t/postgres
    install -d -o 10001 -g 10001 -m 750 /t/s3
    ls -ld /t/postgres /t/s3'

if [ -e "$STORAGE/torus.env" ]; then
    echo "== torus.env present"
else
    echo "== next: write torus.env with make-env.sh (see mojave/README.md)"
fi
