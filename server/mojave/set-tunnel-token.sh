#!/usr/bin/env bash
# Save the Cloudflare Tunnel token for mojave's Torus and start the tunnel.
# Run interactively on mojave, as josh:
#
#     bash ~/mirror/apps/Torus/deploy/mojave/set-tunnel-token.sh
#
# Paste the token, or the whole install command the Cloudflare dashboard
# shows (`... cloudflared ... --token eyJ...` or `... service install eyJ...`):
# only its last word is kept. Input is hidden, nothing is echoed or placed in
# argv (other users on mojave can see every process's argv), and the file is
# josh-only. Re-run to replace the token.

set -euo pipefail
OUT=/home/josh/storage/torus/cloudflared.env
cd "$(dirname "$0")/.."

read -rsp "Paste the tunnel token or install command (hidden), then Enter: " line
echo
token="${line##* }"
token="$(printf '%s' "$token" | tr -d '[:space:]')"
case "$token" in
    eyJ*) ;;
    *) echo "That doesn't look like a tunnel token (they start with eyJ). Nothing saved." >&2; exit 1 ;;
esac

umask 077
printf 'TUNNEL_TOKEN=%s\n' "$token" > "$OUT"
unset line token
echo "saved $OUT (mode 600). Starting the tunnel..."

docker compose up -d tunnel 2>&1 | grep -v '^ Container' || true
for _ in $(seq 1 20); do
    if docker compose logs tunnel 2>&1 | grep -q 'Registered tunnel connection'; then
        echo "Tunnel connected. You can close this window."
        exit 0
    fi
    sleep 2
done
echo "No connection yet; recent tunnel log:" >&2
docker compose logs --tail 10 tunnel 2>&1 | grep -v -i token >&2
exit 1
