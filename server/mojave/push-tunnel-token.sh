#!/usr/bin/env bash
# Install mojave's Cloudflare Tunnel token from a file on the Mac, then start
# the tunnel. The file may hold the bare token or the whole install command the
# dashboard shows; the first eyJ... string in it is used.
#
#     bash ~/mirror/apps/Torus/deploy/mojave/push-tunnel-token.sh ~/scratch/cloudflare.txt
#
# The token travels only through a pipe into ssh: it is never printed, never in
# argv on either machine (mojave's other users can read every process's argv),
# and lands in mojave:~/storage/torus/cloudflared.env, mode 600.
# Interactive alternative on mojave itself: set-tunnel-token.sh.

set -euo pipefail
FILE="${1:?usage: push-tunnel-token.sh FILE}"
PATTERN='eyJ[A-Za-z0-9+/=_-]{100,}'

if ! grep -qE "$PATTERN" "$FILE"; then
    echo "ERROR: no tunnel token (a long string starting eyJ) in $FILE." >&2
    echo "       In Cloudflare: Networks -> Tunnels -> the tunnel -> Configure; copy the install command." >&2
    exit 1
fi

{ printf 'TUNNEL_TOKEN='; grep -oE "$PATTERN" "$FILE" | head -n 1; } |
    ssh -o BatchMode=yes mojave 'umask 077; cat > ~/storage/torus/cloudflared.env'
echo "token installed on mojave (mode 600); starting the tunnel"

ssh -o BatchMode=yes mojave 'bash -s' <<'EOF'
set -euo pipefail
cd ~/mirror/apps/Torus/deploy
docker compose up -d --force-recreate tunnel 2>&1 | grep -v '^ Container' || true
for _ in $(seq 1 20); do
    if docker compose logs tunnel 2>&1 | grep -q 'Registered tunnel connection'; then
        echo "tunnel connected:"
        docker compose logs tunnel 2>&1 | grep 'Registered tunnel connection' | sed -E 's/.*(connIndex=[0-9]+).*(location=[a-z0-9]+).*/  \1 \2/'
        exit 0
    fi
    sleep 2
done
echo "no connection yet; recent log:" >&2
docker compose logs --tail 10 tunnel 2>&1 | sed -E 's/eyJ[A-Za-z0-9+\/=_-]+/<token>/g' >&2
exit 1
EOF
