#!/usr/bin/env python3
"""
Send built question banks to the Torus course on mojave (the public server,
https://torus.cloudcore-ai.cc). TORUS_SERVER=cloudcoresolutions targets the
private test copy instead; both hold the same project slug.

Run a bank's build script first (it writes <bank dir>/torus/bank.json next to
the QTI zip), then:

    python3 torus_push.py                       # every bank built so far
    python3 torus_push.py U26_Ch20 U26_Ch20_HW  # only banks under these folders
    python3 torus_push.py --publish "Ch 20 banks"   # and publish, for course sections

For each bank, bank.json and its images go to

    <server>:/home/josh/storage/torus/courses/chem-8c-question-banks/
        chNN/<bank id>/      chapter banks       (bank.json, images/)
        exams/<bank id>/     exam banks

the images are synced into the Torus media bucket at the same paths,
torus_qb_sync.exs creates or updates the bank's questions inside the project,
and torus_layout.exs arranges the course (torus_course.json) from every bank
built so far: Did I Get This? questions on section pages, Module Checkpoints
from HW banks, Unit Checkpoints drawing exam questions. Re-running is safe:
unchanged questions and pages are skipped, edited ones get a new revision, and
questions removed from a bank are retired.

Stdlib only; needs ssh and rsync access to the server (docker group). Remote
commands run under `bash -s`, since mojave's login shell is tcsh.

Local Docker mode (--local, or TORUS_LOCAL=1): the same steps against a Torus
stack running in Docker on this machine (server/windows/start.ps1), with no
ssh or rsync. Needs TORUS_PROJECT, the local project's slug (seed_local.py
sets it):

    TORUS_PROJECT=<slug> python torus_push.py --local --publish "Question banks"

The mojave/ssh path above is unchanged.
"""

import argparse
import glob
import json
import os
import shlex
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOST = "josh@" + os.environ.get("TORUS_SERVER", "mojave")
TREE = "/home/josh/storage/torus/courses/chem-8c-question-banks"
DEPLOY = "~/mirror/apps/Torus/deploy"
CONTAINER = "torus-app-1"
PROJECT = os.environ.get("TORUS_PROJECT", "organic_chemistry_mcmurry_open_fbn2j")
STAGE = os.path.expanduser("~/.cache/torus-courses/question-banks-stage")
# Local Docker mode: compose files live in ../server (Windows override on top).
SERVER_DIR = os.path.join(os.path.dirname(HERE), "server")
LOCAL_COMPOSE = ["docker", "compose", "-f", "docker-compose.yml", "-f", "docker-compose.windows.yml"]
# Banks built before toruspack.MEDIA_BASE became site-relative carry this
# absolute prefix; stage() rewrites it so old builds push correctly anywhere.
OLD_MEDIA_PREFIX = "https://cloudcoresolutions.tail57db3f.ts.net:10000/torus-media/"


def run(cmd, **kw):
    print("$", cmd if isinstance(cmd, str) else " ".join(shlex.quote(c) for c in cmd))
    return subprocess.run(cmd, check=True, **kw)


def ssh(script):
    # Fed to bash on stdin: mojave's login shell is tcsh, which cannot parse it.
    print("$ ssh", HOST, "bash -s <<<", script)
    return subprocess.run(["ssh", "-o", "BatchMode=yes", HOST, "bash -s"],
                          input=script.encode(), check=True)


def find_banks(folders):
    roots = [os.path.join(HERE, f) for f in folders] if folders else [HERE]
    found = []
    for root in roots:
        found += glob.glob(os.path.join(root, "**", "torus", "bank.json"), recursive=True)
    return sorted(set(found))


def stage(paths):
    """Copy each bank.json and the images it uses into STAGE/<folder>/."""
    if os.path.isdir(STAGE):
        shutil.rmtree(STAGE)
    folders = []
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            push = json.load(fh)
        folder = push["bank"]["folder"]
        dest = os.path.join(STAGE, folder)
        os.makedirs(os.path.join(dest, "images"))
        with open(path, encoding="utf-8") as fh:
            text = fh.read().replace(OLD_MEDIA_PREFIX, "/torus-media/")
        with open(os.path.join(dest, "bank.json"), "w", encoding="utf-8") as fh:
            fh.write(text)
        img_dir = os.path.join(os.path.dirname(os.path.dirname(path)), push["image_dir"])
        for name in push["images"]:
            shutil.copy2(os.path.join(img_dir, name), os.path.join(dest, "images", name))
        folders.append(folder)
        print(f"  {folder}: {len(push['activities'])} questions, {len(push['images'])} images")
    return folders


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folders", nargs="*", help="build folders to search (default: all)")
    ap.add_argument("--publish", metavar="MESSAGE", help="publish the project afterwards")
    ap.add_argument("--local", action="store_true",
                    default=os.environ.get("TORUS_LOCAL") == "1",
                    help="push into the Torus running in local Docker instead of over ssh")
    args = ap.parse_args()

    paths = find_banks(args.folders)
    if not paths:
        sys.exit("no torus/bank.json found: run the bank's build script first")
    print(f"{len(paths)} bank(s) for project {PROJECT}")
    folders = stage(paths)

    if args.local:
        return push_local(folders, args)

    # 1. bank.json + images into the organized tree on the server
    ssh(f"mkdir -p {TREE}")
    run(["rsync", "-a", STAGE + "/", f"{HOST}:{TREE}/"])

    # 2. images into the media bucket, same paths
    ssh(f"cd {DEPLOY} && docker compose run --rm -T --no-deps -v {TREE}:/src:ro "
        f"--entrypoint aws storage-init --endpoint-url http://storage:9000 s3 sync /src "
        f"s3://torus-media/media/chem-8c-question-banks --exclude '*' --include '*/images/*' "
        f"--only-show-errors 2>&1 | grep -v '^ Container' || true")

    # 3. the course layout, from every bank built so far (not just these)
    layout = build_layout(find_banks([]))
    with open(os.path.join(STAGE, "layout.json"), "w", encoding="utf-8") as fh:
        json.dump(layout, fh, ensure_ascii=False)

    # 4. inside Torus: sync the questions, then lay out the course
    files = " ".join(shlex.quote(f"{f}/bank.json") for f in folders)
    in_container = [f"/tmp/qb/{f}/bank.json" for f in folders]
    expr = (f'Code.eval_file("/tmp/qb/torus_qb_sync.exs"); Code.eval_file("/tmp/qb/torus_layout.exs"); '
            f'TorusQB.sync({json.dumps(PROJECT)}, {json.dumps(in_container)}); '
            f'TorusLayout.apply({json.dumps(PROJECT)}, "/tmp/qb/layout.json")')
    if args.publish:
        expr += (f'; a = Oli.Accounts.get_author_by_email(System.get_env("ADMIN_EMAIL")); '
                 f'{{:ok, _}} = Oli.Publishing.publish_project(Oli.Authoring.Course.get_project_by_slug('
                 f'{json.dumps(PROJECT)}), {json.dumps(args.publish)}, a.id); IO.puts("published")')
    else:
        expr += '; IO.puts("not published: course sections see these changes after the next publish")'
    scripts = [os.path.join(HERE, s) for s in ("torus_qb_sync.exs", "torus_layout.exs")]
    # A private folder, not /tmp: these scripts run inside Torus, and mojave is
    # shared -- another user could swap a file in /tmp before docker cp reads it.
    ssh("install -d -m 700 ~/.cache/torus-push")
    run(["scp", "-q", *scripts, os.path.join(STAGE, "layout.json"), f"{HOST}:.cache/torus-push/"])
    ssh(f"set -e; cd {DEPLOY}; "
        f"docker exec -u root {CONTAINER} rm -rf /tmp/qb; "
        f"docker exec {CONTAINER} mkdir -p /tmp/qb; "
        f"for f in torus_qb_sync.exs torus_layout.exs layout.json; do docker cp ~/.cache/torus-push/$f {CONTAINER}:/tmp/qb/$f; done; "
        f"tar -C {TREE} -cf - {files} | docker exec -i {CONTAINER} tar -C /tmp/qb -xf -; "
        f"docker compose exec -T app bin/oli rpc {shlex.quote(expr)} 2>&1 | grep -v RELEASE_NODE || true; "
        f"docker exec -u root {CONTAINER} rm -rf /tmp/qb; rm -f ~/.cache/torus-push/torus_qb_sync.exs ~/.cache/torus-push/torus_layout.exs ~/.cache/torus-push/layout.json")


def push_local(folders, args):
    """The same four steps as main(), against the local Docker stack."""
    if "TORUS_PROJECT" not in os.environ:
        sys.exit("--local needs TORUS_PROJECT=<slug of the local project> (seed_local.py sets it)")

    def compose(*a, **kw):
        print("$ docker compose", *a)
        return subprocess.run([*LOCAL_COMPOSE, *a], cwd=SERVER_DIR, check=True, **kw)

    def docker(*a, **kw):
        print("$ docker", *a)
        return subprocess.run(["docker", *a], check=True, **kw)

    # 1. images into the media bucket, same paths as on the server
    compose("run", "--rm", "-T", "--no-deps", "-v", f"{STAGE}:/src:ro",
            "--entrypoint", "aws", "storage-init", "--endpoint-url", "http://storage:9000",
            "s3", "sync", "/src", "s3://torus-media/media/chem-8c-question-banks",
            "--exclude", "*", "--include", "*/images/*", "--only-show-errors")

    # 2. the course layout, from every bank built so far (not just these)
    layout = build_layout(find_banks([]))
    with open(os.path.join(STAGE, "layout.json"), "w", encoding="utf-8") as fh:
        json.dump(layout, fh, ensure_ascii=False)

    # 3. banks, scripts and layout into the container's private /tmp/qb
    docker("exec", "-u", "root", CONTAINER, "rm", "-rf", "/tmp/qb")
    docker("exec", CONTAINER, "mkdir", "-p", "/tmp/qb")
    for f in folders:
        docker("exec", CONTAINER, "mkdir", "-p", f"/tmp/qb/{f}")
        docker("cp", os.path.join(STAGE, f, "bank.json"), f"{CONTAINER}:/tmp/qb/{f}/bank.json")
    for name in ("torus_qb_sync.exs", "torus_layout.exs"):
        docker("cp", os.path.join(HERE, name), f"{CONTAINER}:/tmp/qb/{name}")
    docker("cp", os.path.join(STAGE, "layout.json"), f"{CONTAINER}:/tmp/qb/layout.json")

    # 4. inside Torus: sync the questions, then lay out the course
    in_container = [f"/tmp/qb/{f}/bank.json" for f in folders]
    expr = (f'Code.eval_file("/tmp/qb/torus_qb_sync.exs"); Code.eval_file("/tmp/qb/torus_layout.exs"); '
            f'TorusQB.sync({json.dumps(PROJECT)}, {json.dumps(in_container)}); '
            f'TorusLayout.apply({json.dumps(PROJECT)}, "/tmp/qb/layout.json")')
    if args.publish:
        expr += (f'; a = Oli.Accounts.get_author_by_email(System.get_env("ADMIN_EMAIL")); '
                 f'{{:ok, _}} = Oli.Publishing.publish_project(Oli.Authoring.Course.get_project_by_slug('
                 f'{json.dumps(PROJECT)}), {json.dumps(args.publish)}, a.id); IO.puts("published")')
    else:
        expr += '; IO.puts("not published: course sections see these changes after the next publish")'
    try:
        compose("exec", "-T", "app", "bin/oli", "rpc", expr)
    finally:
        subprocess.run(["docker", "exec", "-u", "root", CONTAINER, "rm", "-rf", "/tmp/qb"])


def build_layout(paths):
    """torus_course.json plus where every built bank's questions go."""
    with open(os.path.join(HERE, "torus_course.json"), encoding="utf-8") as fh:
        course = json.load(fh)
    banks = []
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            banks.append(json.load(fh))
    banks.sort(key=lambda b: (b["bank"].get("sort") or "", b["bank"]["id"]))
    practice, homework, exam_units = [], [], {}
    for b in banks:
        info, acts = b["bank"], b["activities"]
        if info["kind"] == "practice":
            practice += [{"key": a["key"], "chapter": info["chapter"], "section": a.get("section")} for a in acts]
        elif info["kind"] == "homework":
            homework.append({"chapter": info["chapter"], "bank_id": info["id"], "topic": info["topic"],
                             "sort": info["sort"], "keys": [a["key"] for a in acts]})
        else:
            for a in acts:
                if a.get("unit"):
                    exam_units[str(a["unit"])] = exam_units.get(str(a["unit"]), 0) + 1
    return {"course": course, "practice": practice, "homework": homework, "exam_units": exam_units}


if __name__ == "__main__":
    main()
