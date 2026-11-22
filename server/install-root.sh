#!/usr/bin/env bash
# The root half of the Torus deployment. Run once, in a human terminal on
# cloudcoresolutions -- sudo asks for a password there, and a plain
# `ssh host 'command'` has no terminal to ask from:
#
#     ~/mirror/apps/Torus/deploy/make-env.sh          # as josh, first
#     sudo ~/mirror/apps/Torus/deploy/install-root.sh
#
# Then log in again (so the docker group applies) and run ./redeploy.sh.
# Safe to re-run: every step checks before it changes anything.

set -euo pipefail

if [ "$(id -u)" -ne 0 ]; then
    echo "ERROR: run with sudo." >&2
    exit 1
fi

OWNER=josh
STORAGE=/home/$OWNER/storage/torus
ENV_SRC=/home/$OWNER/torus.env.new
ENV_DST=/etc/torus.env
# The images' service users. Each data directory must belong to its user.
POSTGRES_UID=999
RUSTFS_UID=10001

echo "== 1. Docker (Ubuntu's focal-updates: docker.io 26.1, compose v2 2.27, buildx 0.14)"
apt-get update -q
apt-get install -y -q docker.io docker-compose-v2 docker-buildx

echo "== 2. Container log rotation"
# json-file logs grow without bound by default. Only written if there is no
# daemon.json yet, so an existing one is never clobbered.
if [ ! -e /etc/docker/daemon.json ]; then
    cat > /etc/docker/daemon.json <<'JSON'
{
  "log-driver": "json-file",
  "log-opts": { "max-size": "10m", "max-file": "3" }
}
JSON
    systemctl restart docker
fi
systemctl enable --now docker

echo "== 3. docker group for $OWNER"
# Lets josh build and inspect the stack without sudo. Membership is
# root-equivalent, like the lxd group josh is already in.
usermod -aG docker "$OWNER"

echo "== 4. $ENV_DST"
if [ -e "$ENV_DST" ]; then
    echo "$ENV_DST already exists; left alone."
elif [ -s "$ENV_SRC" ]; then
    install -m 640 -o root -g docker "$ENV_SRC" "$ENV_DST"
    shred -u "$ENV_SRC"
    echo "installed $ENV_DST (root:docker 0640); $ENV_SRC shredded."
else
    echo "ERROR: no $ENV_SRC. Run make-env.sh as $OWNER first." >&2
    exit 1
fi

echo "== 5. Data directories under $STORAGE"
install -d -o "$OWNER" -g "$OWNER" -m 750 "$STORAGE"
# Postgres 18's entrypoint chowns only its versioned PGDATA (18/docker), not
# the mount point, and cannot reach PGDATA through a root-owned 700 parent.
install -d -o "$POSTGRES_UID" -g "$POSTGRES_UID" -m 700 "$STORAGE/postgres"
install -d -o "$RUSTFS_UID" -g "$RUSTFS_UID" -m 750 "$STORAGE/s3"

echo "== 6. tailscale serve on :10000 (tailnet only)"
# :443 and :8443 already serve taxes, ed_research and dadt_punk; 10000 is the
# remaining port tailscale serve allows for HTTPS. Mount paths are stripped and
# the target path prepended, as for /ed_research.
tailscale serve --bg --https=10000 http://127.0.0.1:8507
tailscale serve --bg --https=10000 --set-path=/torus-media http://127.0.0.1:8508/torus-media
tailscale serve status

echo
echo "Done. Log out and back in as $OWNER, then:"
echo "    cd ~/mirror/apps/Torus/deploy && ./redeploy.sh"
