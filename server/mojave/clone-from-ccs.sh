#!/usr/bin/env bash
# Copy cloudcoresolutions' Torus onto mojave: database, media buckets and the
# organized course tree. Run on the Mac (it can ssh to both) once, after
# mojave/setup.sh and make-env.sh and before mojave's app first starts:
#
#     bash ~/mirror/apps/Torus/deploy/mojave/clone-from-ccs.sh
#
# Data flows ccs -> Mac -> mojave through pipes; nothing is left on the Mac.
# mojave's import.sh refuses to restore over a database that has tables.

set -euo pipefail
SRC=cloudcoresolutions
DST=mojave
DEPLOY=mirror/apps/Torus/deploy         # under josh's home on both
STORAGE=/home/josh/storage/torus
SSH=(ssh -o BatchMode=yes)

echo "== 1. database"
"${SSH[@]}" "$SRC" "cd $DEPLOY && docker compose exec -T postgres sh -c 'pg_dump -U \"\$POSTGRES_USER\" -d \"\$POSTGRES_DB\" -Fc'" |
    "${SSH[@]}" "$DST" "bash $DEPLOY/mojave/import.sh db"

echo "== 2. media buckets"
# The aws-cli image has no tar, so each bucket is synced into a josh-owned
# folder on ccs, streamed, and removed.
"${SSH[@]}" "$SRC" "set -e
    X=\$(mktemp -d $STORAGE/export.XXXXXX)
    trap 'rm -rf \"\$X\"' EXIT
    cd $DEPLOY
    for b in torus-media torus-xapi torus-blob; do
        mkdir -p \"\$X/\$b\"
        docker compose run --rm -T --no-deps --user \$(id -u):\$(id -g) -e HOME=/tmp -v \"\$X:/x\" \
            --entrypoint aws storage-init --endpoint-url http://storage:9000 \
            s3 sync s3://\$b /x/\$b --only-show-errors </dev/null 2>&1 | grep -v '^ Container' >&2 || true
    done
    tar -C \"\$X\" -cf - ." |
    "${SSH[@]}" "$DST" "bash $DEPLOY/mojave/import.sh media"

echo "== 3. course tree"
"${SSH[@]}" "$SRC" "tar -C $STORAGE/courses -cf - ." |
    "${SSH[@]}" "$DST" "bash $DEPLOY/mojave/import.sh courses"

echo "== 4. media links"
"${SSH[@]}" "$DST" "bash $DEPLOY/mojave/import.sh rewrite"

echo "done. Start the app on mojave: cd ~/$DEPLOY && docker compose up -d --wait app proxy"
