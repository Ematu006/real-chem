#!/usr/bin/env python3
"""
Seed the local Docker Torus (server/windows/start.ps1) with CHEM 8C.

    seed-local.ps1                      # everything below, in order
    python seed_local.py --chapters 20  # one chapter, for a quick check

Steps (each is safe to re-run; finished work is skipped):

  1. textbook   clone OpenStax's Organic Chemistry source, fetch its exercises,
                run textbook/build_course.py -> digest zip + figures
  2. media      sync the textbook figures into the torus-media bucket
  3. ingest     create the Torus project from the digest (once)
  4. banks      build every question bank (question-banks/build_*.py, in a
                container) and push
                them with torus_push.py --local, which also lays the course out
  5. publish    publish the project, make the "CHEM 8C" template (product)
  6. accounts   one CHEM 8C section, with an Instructor and a Student account
                enrolled (torus_accounts.exs, reused from server/mojave)

Account emails and passwords come from server/.env.local (STUDENT_* and
INSTRUCTOR_*, written by make-env.ps1). Passwords are copied into the container
as a file, never put on a command line, and the copy is removed afterwards.
Stdlib plus Pillow (for the textbook build); seed-local.ps1 sets up the venv.
Question banks build in Docker (Dockerfile.qb-builder). The mojave/ssh path in question-banks/torus_push.py is untouched.
"""

import argparse
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SERVER = os.path.dirname(HERE)
REPO = os.path.dirname(SERVER)
# Short on purpose: the textbook build nests paths well past Windows' 260-character
# limit under a deep repo path. Override with TORUS_COURSES_CACHE.
CACHE = os.environ.get("TORUS_COURSES_CACHE") or os.path.join(os.environ.get("SystemDrive", "C:") + os.sep, "tc")
BUILD_OUT = os.path.join(CACHE, "build", "organic-chemistry")
QB = os.path.join(REPO, "question-banks")
CONTAINER = "torus-app-1"
PROJECT_TITLE = "Organic Chemistry (McMurry, OpenStax 10e)"
TEMPLATE_TITLE = "CHEM 8C: Organic Chemistry III (template)"
SECTION_TITLE = "CHEM 8C: Organic Chemistry III"
COMPOSE = ["docker", "compose", "-f", "docker-compose.yml", "-f", "docker-compose.windows.yml"]

ENV = dict(os.environ, PYTHONUTF8="1", TORUS_COURSES_CACHE=CACHE)


def say(msg):
    print(f"\n== {msg}", flush=True)


def run(cmd, cwd=None, env=None, capture=False, check=True):
    print("$", " ".join(cmd), flush=True)
    return subprocess.run(cmd, cwd=cwd, env=env or ENV, check=check,
                          capture_output=capture, text=True, encoding="utf-8")


def compose(*args, **kw):
    return run([*COMPOSE, *args], cwd=SERVER, **kw)


def read_env(key):
    with open(os.path.join(SERVER, ".env.local"), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith(key + "="):
                return line.split("=", 1)[1].strip()
    raise SystemExit(f"{key} missing from server/.env.local; run make-env.ps1")


def rpc(expr):
    """Run an Elixir expression inside the live node; return its stdout."""
    try:
        out = compose("exec", "-T", "app", "bin/oli", "rpc", expr, capture=True).stdout
    except subprocess.CalledProcessError as e:
        print(e.stdout or "", e.stderr or "")
        raise
    print(out)
    return out


def load_scripts(*names):
    """Copy scripts into the container's private /tmp/seed and eval them."""
    run(["docker", "exec", "-u", "root", CONTAINER, "rm", "-rf", "/tmp/seed"])
    run(["docker", "exec", CONTAINER, "mkdir", "-p", "-m", "700", "/tmp/seed"])
    for path in names:
        run(["docker", "cp", path, f"{CONTAINER}:/tmp/seed/{os.path.basename(path)}"])
    return "; ".join(f'Code.eval_file("/tmp/seed/{os.path.basename(p)}")' for p in names if p.endswith(".exs"))


def cleanup_scripts():
    run(["docker", "exec", "-u", "root", CONTAINER, "rm", "-rf", "/tmp/seed"], check=False)


def aws_sync(src_dir, dest, *filters):
    compose("run", "--rm", "-T", "--no-deps", "-v", f"{src_dir}:/src:ro",
            "--entrypoint", "aws", "storage-init", "--endpoint-url", "http://storage:9000",
            "s3", "sync", "/src", dest, "--exclude", "*", *filters, "--only-show-errors")


def step_textbook(chapters):
    say("1. textbook: OpenStax source, exercises, digest")
    src = os.path.join(CACHE, "osbooks-organic-chemistry")
    if not os.path.isdir(os.path.join(src, ".git")):
        os.makedirs(CACHE, exist_ok=True)
        run(["git", "clone", "--depth", "1", "https://github.com/openstax/osbooks-organic-chemistry.git", src])
    if not os.path.exists(os.path.join(CACHE, "exercises", "exercises.json")):
        run([sys.executable, os.path.join(REPO, "textbook", "fetch_exercises.py")])
    global BUILD_OUT
    if chapters:   # a smoke-test build must never be mistaken for the full book
        BUILD_OUT += "-ch" + chapters.replace(",", "_")
    zips = glob.glob(os.path.join(BUILD_OUT, "digest", "*-digest.zip"))
    if not zips or chapters:
        cmd = [sys.executable, os.path.join(REPO, "textbook", "build_course.py"), "--out", BUILD_OUT]
        if chapters:
            cmd += ["--chapters", chapters]
        run(cmd)
        zips = glob.glob(os.path.join(BUILD_OUT, "digest", "*-digest.zip"))
    if not zips:
        raise SystemExit("build_course.py produced no digest zip")
    return zips[0]


def step_media():
    say("2. media: textbook figures into the torus-media bucket")
    aws_sync(BUILD_OUT, "s3://torus-media/media/organic-chemistry",
             "--include", "*/figures/*", "--include", "*/exercises/images/*")


def step_ingest(zip_path):
    say("3. ingest: create the Torus project")
    helpers = os.path.join(HERE, "torus_local.exs")
    try:
        load = load_scripts(helpers)
        run(["docker", "cp", zip_path, f"{CONTAINER}:/tmp/seed/digest.zip"])
        out = rpc(f'{load}; TorusLocal.ingest("/tmp/seed/digest.zip", {json.dumps(PROJECT_TITLE)})')
    finally:
        cleanup_scripts()
    m = re.search(r"project (?:created|exists) (\S+)", out)
    if not m:
        raise SystemExit("ingest did not report a project slug (see output above)")
    return m.group(1)


def step_banks(slug, publish_msg):
    say("4. question banks: build, push, lay out the course")
    # RDKit runs in a Linux container: Windows Application Control can block its
    # native DLLs on the host, and this keeps the toolchain identical to Josh's.
    run(["docker", "build", "-q", "-t", "chem8c-qb-builder:local", "-f",
         os.path.join(HERE, "Dockerfile.qb-builder"), HERE])
    loop = ('rc=0; python make_exam2_figures.py >/dev/null || { echo "!! make_exam2_figures.py failed"; rc=1; }; '
            'for b in build_*.py; do case "$b" in build_qti.py) continue;; esac; '
            'python "$b" >/dev/null || { echo "!! $b failed"; rc=1; }; done; echo builders done; exit $rc')
    run(["docker", "run", "--rm", "-e", "PYTHONUTF8=1", "-v", f"{QB}:/work",
         "chem8c-qb-builder:local", "sh", "-c", loop])
    env = dict(ENV, TORUS_PROJECT=slug, TORUS_LOCAL="1")
    run([sys.executable, os.path.join(QB, "torus_push.py"), "--local", "--publish", publish_msg],
        cwd=QB, env=env)


def step_publish_and_template(slug):
    say("5. publish and create the CHEM 8C template")
    helpers = os.path.join(HERE, "torus_local.exs")
    try:
        load = load_scripts(helpers)
        rpc(f'{load}; TorusLocal.publish({json.dumps(slug)}, "Local seed", true)')
        out = rpc(f'{load}; TorusLocal.ensure_template({json.dumps(slug)}, {json.dumps(TEMPLATE_TITLE)})')
    finally:
        cleanup_scripts()
    m = re.search(r"template (?:created|exists) (\S+)", out)
    if not m:
        raise SystemExit("no template slug reported (see output above)")
    return m.group(1)


def step_accounts(template):
    say("6. accounts: CHEM 8C section, Instructor and Student")
    spec = {
        "template": template,
        "title": SECTION_TITLE,
        "start_date": "2026-01-01T00:00:00Z",
        "end_date": None,
        "accounts": [
            {"role": "instructor", "email": read_env("INSTRUCTOR_EMAIL"), "given_name": "Local",
             "family_name": "Instructor", "password": read_env("INSTRUCTOR_PASSWORD")},
            {"role": "student", "email": read_env("STUDENT_EMAIL"), "given_name": "Local",
             "family_name": "Student", "password": read_env("STUDENT_PASSWORD")},
        ],
    }
    spec_path = os.path.join(HERE, ".cache", "accounts-spec.json")
    os.makedirs(os.path.dirname(spec_path), exist_ok=True)
    fd = os.open(spec_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(spec, fh)
    try:
        load = load_scripts(os.path.join(SERVER, "mojave", "torus_accounts.exs"))
        run(["docker", "cp", spec_path, f"{CONTAINER}:/tmp/seed/spec.json"])
        out = rpc(f'{load}; TorusAccounts.apply("/tmp/seed/spec.json")')
    finally:
        cleanup_scripts()
        if os.path.exists(spec_path):
            os.remove(spec_path)
    m = re.findall(r"^section (?!exists$|created$)(\S+)$", out, re.M)
    return m[-1] if m else None


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chapters", help="build only these textbook chapters, e.g. 20 or 20,21 (default: all)")
    ap.add_argument("--skip-banks", action="store_true", help="textbook and accounts only")
    args = ap.parse_args()

    zip_path = step_textbook(args.chapters)
    step_media()
    slug = step_ingest(zip_path)
    print(f"project slug: {slug}")
    if not args.skip_banks:
        step_banks(slug, "CHEM 8C local seed")
    template = step_publish_and_template(slug)
    section = step_accounts(template)

    host, port = read_env("HOST"), read_env("PORT")
    print(f"\nDone. Project {slug}, template {template}, section {section}.")
    print(f"Student view: https://{host}:{port}/sections/{section}  (sign in at /users/log_in)")


if __name__ == "__main__":
    main()
