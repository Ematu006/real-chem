#!/usr/bin/env bash
# Create (or reuse) a course section from a Torus template, plus accounts in it.
# Run on mojave as josh, with the roster on stdin -- e.g. from the Mac:
#
#     ssh mojave bash mirror/apps/Torus/deploy/mojave/add-accounts.sh \
#         chem_8c_organic_chemistry_iii "CHEM 8C: Organic Chemistry III" < roster.csv
#
# roster.csv, one account per line (a header line is skipped):
#     role,email,given_name,family_name
#     instructor,admin,Joshua,Hartman          <- "admin": this server's ADMIN_EMAIL
#     student,student1@cloudcore-ai.cc,Student,1
#
# Optional 3rd and 4th arguments: start and end dates (YYYY-MM-DD, midnight
# Pacific); default today (Pacific) and no end date.
#
# New accounts get a generated password (16 letters/digits in 4 groups).
# Email and password go to ~/storage/torus/accounts/<section slug>.txt
# (josh-only, 600). Existing accounts are enrolled but keep their password.
# Nothing secret is printed or put in any command line, which every user on
# mojave can read; the spec is copied into the container's private /tmp and
# removed afterwards. Students sign in at /users/log_in -- no email is sent.

set -euo pipefail
TEMPLATE="${1:?usage: add-accounts.sh TEMPLATE_SLUG \"SECTION TITLE\" [START [END]] < roster.csv}"
TITLE="${2:?section title required}"
START="${3:-$(TZ=America/Los_Angeles date +%F)}"
END="${4:-}"

cd "$(dirname "$0")/.."
ACCOUNTS=/home/josh/storage/torus/accounts
CONTAINER=torus-app-1
umask 077
mkdir -p "$ACCOUNTS"
WORK="$(mktemp -d "$ACCOUNTS/.work.XXXXXX")"
cleanup() {
    rm -rf "$WORK"
    docker exec -u root "$CONTAINER" rm -rf /tmp/acct >/dev/null 2>&1 || true
}
trap cleanup EXIT

cat > "$WORK/roster.csv"

# Spec with generated passwords, built in Python (passwords never in argv).
TEMPLATE="$TEMPLATE" TITLE="$TITLE" START="$START" END="$END" python3 - "$WORK" <<'PY'
import csv, datetime, json, os, re, secrets, sys
from zoneinfo import ZoneInfo
work = sys.argv[1]
env = open("/home/josh/storage/torus/torus.env").read()
admin = re.search(r"^ADMIN_EMAIL=(.+)$", env, re.M).group(1).strip()
alphabet = "abcdefghjkmnpqrstuvwxyz23456789"   # no 0/o, 1/l/i
accounts = []
for row in csv.reader(open(os.path.join(work, "roster.csv"))):
    row = [c.strip() for c in row]
    if not row or not row[0] or row[0].startswith("#") or row[0] == "role":
        continue
    role, email, given, family = (row + ["", "", "", ""])[:4]
    if role not in ("student", "instructor"):
        sys.exit(f"bad role {role!r} (student or instructor)")
    accounts.append({"role": role, "email": admin if email == "admin" else email,
                     "given_name": given, "family_name": family,
                     "password": "-".join("".join(secrets.choice(alphabet) for _ in range(4)) for _ in range(4))})
if not accounts:
    sys.exit("roster is empty")
def date(d):   # midnight Pacific that day, as UTC (handles PST/PDT)
    if not d:
        return None
    local = datetime.datetime.fromisoformat(d).replace(tzinfo=ZoneInfo("America/Los_Angeles"))
    return local.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
spec = {"template": os.environ["TEMPLATE"], "title": os.environ["TITLE"],
        "start_date": date(os.environ["START"]), "end_date": date(os.environ["END"]),
        "accounts": accounts}
json.dump(spec, open(os.path.join(work, "spec.json"), "w"))
print(f"{len(accounts)} account(s) in the roster")
PY

docker exec -u root "$CONTAINER" rm -rf /tmp/acct
docker exec "$CONTAINER" mkdir -p -m 700 /tmp/acct
docker cp -q "$WORK/spec.json" "$CONTAINER:/tmp/acct/spec.json"
docker cp -q mojave/torus_accounts.exs "$CONTAINER:/tmp/acct/torus_accounts.exs"
docker exec -u root "$CONTAINER" sh -c 'chown -R nobody /tmp/acct 2>/dev/null; chmod 600 /tmp/acct/spec.json' || true

docker compose exec -T app bin/oli rpc \
    'Code.eval_file("/tmp/acct/torus_accounts.exs"); TorusAccounts.apply("/tmp/acct/spec.json")' \
    </dev/null 2>&1 | grep -v RELEASE_NODE | tee "$WORK/result.txt"

slug="$(sed -n 's/^section //p' "$WORK/result.txt" | grep -v '^created$\|^exists$' | tail -n 1)"
if [ -z "$slug" ]; then
    echo "ERROR: no section in the result; nothing recorded." >&2
    exit 1
fi

# Record the new accounts' passwords (josh-only file).
OUT="$ACCOUNTS/$slug.txt"
python3 - "$WORK" "$OUT" "$slug" "$TITLE" <<'PY'
import json, os, sys, datetime
work, out, slug, title = sys.argv[1:5]
spec = json.load(open(os.path.join(work, "spec.json")))
created = {line.split()[2] for line in open(os.path.join(work, "result.txt"))
           if line.startswith("created ")}
host = [l.split("=", 1)[1].strip() for l in open("/home/josh/storage/torus/torus.env")
        if l.startswith("HOST=")][0]
new = not os.path.exists(out)
with open(out, "a") as fh:
    if new:
        fh.write(f"# {title}\n# Section: https://{host}/sections/{slug}\n"
                 f"# Sign in: https://{host}/users/log_in  (students and instructors; authoring is /authors/log_in)\n\n")
    rows = [a for a in spec["accounts"] if a["email"] in created]
    if rows:
        fh.write(f"# added {datetime.date.today()}\n")
        for a in rows:
            fh.write(f"{a['role']:<11} {a['given_name']} {a['family_name']:<10} {a['email']:<36} {a['password']}\n")
print(f"{len(rows)} new account(s) recorded in {out} (mode 600)")
PY
