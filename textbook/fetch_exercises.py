#!/usr/bin/env python3
"""
Download every OpenStax exercise embedded in Organic Chemistry: A Tenth Edition.

The book's CNXML embeds its in-chapter and end-of-chapter problems by
reference (<link class="os-embed" url="#exercise/20-02-OC-P03"/>); the text,
images and solutions live in the public OpenStax Exercises API. This saves
them all, plus their images, so the digest build never needs the network.

    python3 fetch_exercises.py            # into ~/.cache/torus-courses/exercises

Re-running replaces exercises.json and fetches only images not already saved.
Stdlib only.
"""

import hashlib
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

CACHE = os.path.expanduser(os.environ.get("TORUS_COURSES_CACHE", "~/.cache/torus-courses"))
OUT = os.path.join(CACHE, "exercises")
API = "https://exercises.openstax.org/api/exercises"
QUERY = 'tag:"book-slug:organic-chemistry"'
PER_PAGE = 100  # the API's maximum


def get_json(url):
    req = urllib.request.Request(url, headers={"Accept": "application/json",
                                               "User-Agent": "torus-course-builder"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # transient network errors: back off and retry
            if attempt == 4:
                raise
            print(f"  retry after {e}", file=sys.stderr)
            time.sleep(2 ** attempt)


def download(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": "torus-course-builder"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r, open(path + ".part", "wb") as f:
                f.write(r.read())
            os.replace(path + ".part", path)
            return
        except Exception as e:
            if attempt == 4:
                raise
            print(f"  retry {os.path.basename(path)} after {e}", file=sys.stderr)
            time.sleep(2 ** attempt)


def main():
    os.makedirs(os.path.join(OUT, "images"), exist_ok=True)

    items, page = [], 1
    while True:
        q = urllib.parse.urlencode({"q": QUERY, "per_page": PER_PAGE, "page": page})
        d = get_json(f"{API}?{q}")
        items.extend(d["items"])
        print(f"page {page}: {len(items)}/{d['total_count']}")
        if len(items) >= d["total_count"] or not d["items"]:
            break
        page += 1

    # Several versions of one exercise can match; keep the newest per nickname.
    newest = {}
    for it in items:
        nick = it.get("nickname")
        if nick and (nick not in newest or it["version"] > newest[nick]["version"]):
            newest[nick] = it
    with open(os.path.join(OUT, "exercises.json"), "w") as f:
        json.dump(newest, f, indent=1, sort_keys=True)
    print(f"{len(newest)} exercises by nickname")

    # Distinct images can share a file name (one blob per upload), so a name
    # used by more than one URL gets a hash of its URL appended. images.json
    # maps every URL to its local file for the digest build.
    # The images list misses a few that only appear in an <img> in the HTML.
    images = {img["url"] for it in newest.values() for img in it.get("images", [])}
    for it in newest.values():
        htmls = [it.get("stimulus_html") or ""]
        for q in it.get("questions", []):
            htmls.append(q.get("stem_html") or "")
            htmls += [s.get("content_html") or "" for s in q.get("collaborator_solutions", [])]
            htmls += [a.get("content_html") or "" for a in q.get("answers", [])]
        for h in htmls:
            images.update(u for u in re.findall(r'<img[^>]*\ssrc="([^"]+)"', h) if u.startswith("http"))
    images = sorted(images)
    by_name = {}
    for url in images:
        by_name.setdefault(os.path.basename(urllib.parse.urlparse(url).path), []).append(url)
    files = {}
    for name, urls in by_name.items():
        for url in urls:
            if len(urls) == 1:
                files[url] = name
            else:
                stem, ext = os.path.splitext(name)
                files[url] = f"{stem}-{hashlib.sha1(url.encode()).hexdigest()[:8]}{ext}"
        if len(urls) > 1:  # an earlier run may have saved one of them under the bare name
            bare = os.path.join(OUT, "images", name)
            if os.path.exists(bare):
                os.remove(bare)

    fetched = 0
    for url, name in files.items():
        path = os.path.join(OUT, "images", name)
        if not os.path.exists(path):
            download(url, path)
            fetched += 1
    with open(os.path.join(OUT, "images.json"), "w") as f:
        json.dump(files, f, indent=1, sort_keys=True)
    shared = sum(len(u) for u in by_name.values() if len(u) > 1)
    print(f"{len(images)} images referenced ({shared} share a file name), {fetched} downloaded")


if __name__ == "__main__":
    main()
