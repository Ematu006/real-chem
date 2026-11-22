#!/usr/bin/env bash
# mojave's half of clone-from-ccs.sh: each subcommand reads what the Mac pipes
# in from cloudcoresolutions. Run as josh in deploy/ (needs deploy/.env).
#
#     import.sh db       stdin: pg_dump -Fc   -> restored into the empty database
#     import.sh media    stdin: tar of bucket folders (torus-media/, ...) -> buckets
#     import.sh courses  stdin: tar of storage/torus/courses -> same path here
#     import.sh rewrite  rewrite-media-urls.sql: ccs media links -> /torus-media/...
#
# db refuses a database that already has tables, so a live mojave is never
# overwritten by a second copy.

set -euo pipefail
cd "$(dirname "$0")/.."
STORAGE=/home/josh/storage/torus
IMPORT="$STORAGE/import"
umask 077
mkdir -p "$IMPORT"

# `docker compose exec -T` forwards stdin, so anything not meant to read the
# piped-in data must get </dev/null -- otherwise it swallows the stream's start.
psql() {
    docker compose exec -T postgres sh -c 'psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" "$@"' psql "$@"
}
q() { psql -Atc "$1" </dev/null; }

case "${1:-}" in
db)
    tables="$(q "select count(*) from pg_tables where schemaname = 'public'")"
    if [ "$tables" != 0 ]; then
        echo "ERROR: mojave's database already has $tables tables; not restoring over it." >&2
        exit 1
    fi
    cat > "$IMPORT/oli.dump"
    echo "   dump: $(du -h "$IMPORT/oli.dump" | cut -f1)"
    docker compose exec -T postgres sh -c \
        'pg_restore -U "$POSTGRES_USER" -d "$POSTGRES_DB" --no-owner --exit-on-error' < "$IMPORT/oli.dump"
    echo "   restored: $(q "select count(*) from pg_tables where schemaname = 'public'") tables,"\
         "$(q 'select count(*) from projects') projects, $(q 'select count(*) from revisions') revisions"
    rm -f "$IMPORT/oli.dump"
    ;;
media)
    rm -rf "$IMPORT/media"
    mkdir -p "$IMPORT/media"
    tar -C "$IMPORT/media" -xf -
    for dir in "$IMPORT"/media/*/; do
        bucket="$(basename "$dir")"
        docker compose run --rm -T --no-deps --user "$(id -u):$(id -g)" -e HOME=/tmp \
            -v "$IMPORT/media:/x:ro" --entrypoint aws storage-init \
            --endpoint-url http://storage:9000 s3 sync "/x/$bucket" "s3://$bucket" --only-show-errors \
            </dev/null 2>&1 | grep -v '^ Container' || true
        echo "   $bucket: $(find "$dir" -type f | wc -l) objects"
    done
    rm -rf "$IMPORT/media"
    ;;
courses)
    mkdir -p "$STORAGE/courses"
    chmod 755 "$STORAGE/courses"
    tar -C "$STORAGE/courses" -xf -
    echo "   courses: $(du -sh "$STORAGE/courses" | cut -f1)"
    ;;
rewrite)
    psql < mojave/rewrite-media-urls.sql
    ;;
*)
    sed -n '2,12p' "$0"
    exit 2
    ;;
esac
