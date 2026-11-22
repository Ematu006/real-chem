#!/usr/bin/env python3
"""
Torus packaging for the CHEM 8C question banks, alongside qtipack.py.

qtipack.build_all() calls build_bank() for every bank after its QTI zip, so the
same BANKS data and the same rendered structures also become Torus activities.
Each bank is written to <bank dir>/torus/bank.json; torus_push.py uploads those
to the Torus server (mojave) and syncs them into the Torus project.

Where a bank lands in Torus (classify() works it out from the bank title; the
layout itself is torus_course.json + torus_layout.exs, modelled on REAL Chem):

    practice   "CHEM 8C U26 - Topic (Ch. 20)"      each question is a Did I Get This?
                                                   on the section page named for it in
                                                   torus_placement.json
    homework   "CHEM 8C U26 HW - Topic (Ch. 20)"   the Chapter 20 Module Checkpoint
                                                   (graded; one checkpoint per chapter)
    exam       bank id containing "exam"           Activity Bank only, tagged Exam 1 /
                                                   Exam 2 / Final Exam and with its unit;
                                                   the Unit Checkpoints draw from it

Optional bank fields override the guess: torus_kind, torus_chapter,
torus_title (page topic), torus_tag (exam tag).

Every question becomes an oli_multiple_choice activity keyed
"qb:<bank id>:<slug of its title>", so re-running a build updates the same
activity in Torus instead of adding a copy. Renaming a question gives it a new
key: the old activity is retired and a new one created.
"""

import hashlib
import html.parser
import json
import os
import re

from PIL import Image

import chemdraw

# Site-relative, so the same activities work on any Torus host whose proxy maps
# /torus-media to the media bucket (mojave and cloudcoresolutions both do).
MEDIA_BASE = "/torus-media/media/chem-8c-question-banks"

TITLE_RE = re.compile(r"^CHEM 8C(?: U26)?(?: (HW|Practice))? - (.+?) \(Ch\. ?(\d+)\)$")
EXAM_TAGS = [("final", "Final Exam"), ("exam1", "Exam 1"), ("exam_1", "Exam 1"),
             ("exam2", "Exam 2"), ("exam_2", "Exam 2")]
KIND_RANK = {"practice": 1, "homework": 2}


# --------------------------------------------------------------------------
# Where a bank goes
# --------------------------------------------------------------------------

def classify(bank):
    """-> dict(kind, chapter, topic, tag, folder, sort); folder is relative to the tree."""
    m = TITLE_RE.match(bank["title"])
    kind = bank.get("torus_kind")
    chapter = bank.get("torus_chapter")
    topic = bank.get("torus_title")
    tag = bank.get("torus_tag")

    if not kind:
        if "exam" in bank["id"].lower():
            kind = "exam"
        elif m:
            kind = "homework" if m.group(1) == "HW" else "practice"
        else:
            raise ValueError(f"{bank['id']}: can't tell where this bank goes; "
                             f"set torus_kind (and torus_chapter) on it")

    if kind == "exam":
        if not tag:
            ident = bank["id"].lower()
            tag = next((t for k, t in EXAM_TAGS if k in ident), bank["title"])
        return {"kind": kind, "chapter": None, "topic": topic or bank["title"], "tag": tag,
                "folder": f"exams/{bank['id']}", "sort": None}

    chapter = int(chapter or (m and m.group(3)) or 0)
    topic = topic or (m and m.group(2))
    if not chapter or not topic:
        raise ValueError(f"{bank['id']}: set torus_chapter and torus_title on it")
    # Banks in one chapter sort practice before homework, then by their zip's
    # sequence number (CHEM8C_U26_Ch20_2_Nitriles -> 2), then by topic.
    seq = re.search(r"_Ch\d+_(\d+)_", bank.get("zip_name", ""))
    sort = f"{chapter:02d}/{KIND_RANK[kind]}/{int(seq.group(1)) if seq else 9:02d}/{topic}"
    return {"kind": kind, "chapter": chapter, "topic": topic, "tag": None,
            "folder": f"ch{chapter:02d}/{bank['id']}", "sort": sort}


def page_title(where):
    label = "Homework" if where["kind"] == "homework" else "Practice"
    return f"{where['chapter']} {label}: {where['topic']}"


# --------------------------------------------------------------------------
# HTML -> Torus content
# --------------------------------------------------------------------------

class _Ids:
    def __init__(self, prefix):
        self.prefix, self.n = prefix, 0

    def __call__(self):
        self.n += 1
        return f"{self.prefix}e{self.n}"


class _Tree(html.parser.HTMLParser):
    VOID = {"br", "img", "hr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = {"tag": "root", "attrs": {}, "kids": []}
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = {"tag": tag, "attrs": dict(attrs), "kids": []}
        self.stack[-1]["kids"].append(node)
        if tag not in self.VOID:
            self.stack.append(node)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i]["tag"] == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1]["kids"].append(data)


MARKS = {"strong": "strong", "b": "strong", "em": "em", "i": "em",
         "sub": "sub", "sup": "sup", "u": "underline", "code": "code"}
BLOCKS = {"p", "div", "ul", "ol", "li", "table", "tr", "td", "th", "h1", "h2", "h3", "h4", "blockquote"}


def _leaf(text, marks):
    node = {"text": text}
    for m in marks:
        node[m] = True
    return node


def _tidy(run):
    out = []
    for n in run:
        if "text" in n:
            n = dict(n, text=re.sub(r"\s+", " ", n["text"]))
            if out and "text" in out[-1] and out[-1]["text"].endswith(" ") and n["text"].startswith(" "):
                n["text"] = n["text"][1:]
            if not n["text"]:
                continue
        out.append(n)
    if out and "text" in out[0]:
        out[0] = dict(out[0], text=out[0]["text"].lstrip())
    if out and "text" in out[-1]:
        out[-1] = dict(out[-1], text=out[-1]["text"].rstrip())
    return [n for n in out if "text" not in n or n["text"]]


def _para(run, ids):
    return {"type": "p", "id": ids(), "children": run or [{"text": ""}]}


def _flow(node, ids, marks=()):
    """Blocks from a node whose children mix text, inline and block elements."""
    out, run = [], []

    def flush():
        inl = _tidy(run)
        if any("text" not in n or n["text"].strip() for n in inl):
            out.append(_para(inl, ids))
        run.clear()

    for kid in node["kids"]:
        if isinstance(kid, str):
            run.append(_leaf(kid, marks))
        elif kid["tag"] in ("br", "hr"):
            flush()
        elif kid["tag"] in BLOCKS:
            flush()
            out.extend(_block(kid, ids, marks))
        else:
            run.extend(_inline(kid, marks))
    flush()
    return out


def _inline(node, marks):
    mark = MARKS.get(node["tag"])
    marks = marks + ((mark,) if mark else ())
    out = []
    for kid in node["kids"]:
        out.extend([_leaf(kid, marks)] if isinstance(kid, str) else _inline(kid, marks))
    return out


def _block(node, ids, marks):
    tag = node["tag"]
    if tag in ("ul", "ol"):
        items = [{"type": "li", "id": ids(), "children": _flow(li, ids, marks) or [_para([], ids)]}
                 for li in node["kids"] if isinstance(li, dict) and li["tag"] == "li"]
        return [{"type": tag, "id": ids(), "style": "decimal" if tag == "ol" else "disc",
                 "children": items}] if items else []
    if tag in ("table", "tr"):
        rows = []

        def collect(n):
            for k in n["kids"]:
                if isinstance(k, dict):
                    if k["tag"] == "tr":
                        rows.append(k)
                    else:
                        collect(k)
        if tag == "tr":
            rows.append(node)
        else:
            collect(node)
        trs = [{"type": "tr", "id": ids(), "children": [
                   {"type": c["tag"], "id": ids(), "children": _flow(c, ids, marks) or [_para([], ids)]}
                   for c in r["kids"] if isinstance(c, dict) and c["tag"] in ("td", "th")]}
               for r in rows]
        return [{"type": "table", "id": ids(), "border": "solid", "rowstyle": "plain",
                 "children": trs}] if trs else []
    return _flow(node, ids, marks)


def html_blocks(source, ids):
    p = _Tree()
    p.feed(re.sub(r"<!--.*?-->", "", source or "", flags=re.S))
    p.close()
    return _flow(p.root, ids)


def plain(source):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(source or ""))).strip()


# --------------------------------------------------------------------------
# Activities
# --------------------------------------------------------------------------

def question_key(bank, q, seen):
    """Stable across rebuilds as long as the title is; unique within the bank."""
    base = re.sub(r"[^a-z0-9]+", "-", q["title"].lower()).strip("-")[:60] or "question"
    key, n = base, 2
    while key in seen:
        key, n = f"{base}-{n}", n + 1
    seen.add(key)
    return f"qb:{bank['id']}:{key}"


def _img(url, alt, size, max_width, ids):
    return {"type": "img", "id": ids(), "src": url, "alt": alt or "",
            "width": min(size[0] // chemdraw.SCALE, max_width), "children": [{"text": ""}]}


def mc_activity(key, q, image_url):
    """One question -> the content of an oli_multiple_choice activity."""
    tag = hashlib.sha1(key.encode()).hexdigest()[:6]
    ids = _Ids(f"x{tag}")

    stem = html_blocks(q["stem"], ids)
    if q.get("_scheme_img"):
        name, size = q["_scheme_img"]
        stem.append(_img(image_url(name), q["scheme_alt"], size, 620, ids))

    # Fixed-width ids: Torus matches choices with an unanchored regex, so no id
    # may be a substring of another.
    choice_ids = [f"q{tag}{chr(65 + n)}" for n in range(len(q["choices"]))]
    choices = []
    for n, text in enumerate(q["choices"]):
        if q.get("_choice_imgs"):
            name, alt, size = q["_choice_imgs"][n]
            content = [_img(image_url(name), alt, size, 300, ids)]
        else:
            content = html_blocks(text, ids) or [_para([{"text": plain(text)}], ids)]
        choices.append({"id": choice_ids[n], "content": content})

    # As in Canvas, the one explanation is shown whatever was chosen.
    explanation = html_blocks(q.get("feedback") or "", ids)
    correct = choice_ids[q["correct"]]

    def feedback(verdict):
        return {"id": ids(), "content": [_para([_leaf(verdict, ("strong",))], ids)] + explanation}

    return {
        "stem": {"id": ids(), "content": stem},
        "choices": choices,
        "authoring": {
            "version": 2,
            "parts": [{
                "id": "1", "scoringStrategy": "average", "gradingApproach": "automatic",
                "responses": [
                    {"id": ids(), "rule": f"input like {{{correct}}}", "score": 1, "correct": True,
                     "feedback": feedback("Correct.")},
                    {"id": ids(), "rule": "input like {.*}", "score": 0,
                     "feedback": feedback("Incorrect.")},
                ],
                "hints": [{"id": ids(), "content": [_para([], ids)]} for _ in range(3)],
            }],
            "targeted": [],
            "transformations": [],
            "previewText": plain(q["stem"])[:200],
        },
    }


PLACEMENT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "torus_placement.json")


def load_placement():
    """Question key -> {"section": "20.5"} (practice) or {"unit": 3} (exam).

    Practice questions appear as Did I Get This? on that section's page; exam
    questions are drawn by that unit's checkpoint. Edit torus_placement.json to
    move a question.
    """
    if not os.path.exists(PLACEMENT):
        return {}
    with open(PLACEMENT, encoding="utf-8") as fh:
        return {k: v for k, v in json.load(fh).items() if not k.startswith("_")}


def build_bank(bank, bank_dir, img_dir):
    """Write <bank_dir>/torus/bank.json. Needs qtipack.generate_images to have run."""
    where = classify(bank)
    url_base = f"{MEDIA_BASE}/{where['folder']}/images"
    placement = load_placement()
    seen = set()
    activities = []
    for q in bank["questions"]:
        key = question_key(bank, q, seen)
        content = mc_activity(key, q, lambda name: f"{url_base}/{name}")
        # The sync compares this to skip questions that have not changed.
        digest = hashlib.sha1(json.dumps([q["title"], content], sort_keys=True).encode()).hexdigest()[:16]
        place = placement.get(key, {})
        if where["kind"] == "practice" and "section" not in place:
            print(f"  ! {key}: no section in torus_placement.json; it will not appear on a page")
        if where["kind"] == "exam" and "unit" not in place:
            print(f"  ! {key}: no unit in torus_placement.json; no unit checkpoint will draw it")
        activities.append({"key": key, "title": q["title"], "source": q.get("source", ""),
                           "hash": digest, "section": place.get("section"), "unit": place.get("unit"),
                           "content": content})

    images = sorted({q["_scheme_img"][0] for q in bank["questions"] if q.get("_scheme_img")} |
                    {c[0] for q in bank["questions"] for c in q.get("_choice_imgs", [])})

    # Torus follows the reader's dark mode, where near-black ink on a
    # transparent PNG all but disappears. Torus gets copies flattened onto
    # white (like the textbook's own figures); Canvas keeps the originals.
    tdir = os.path.join(bank_dir, "torus")
    timg_dir = os.path.join(tdir, "images")
    os.makedirs(timg_dir, exist_ok=True)
    for name in images:
        with Image.open(os.path.join(img_dir, name)) as im:
            rgba = im.convert("RGBA")
            flat = Image.new("RGB", rgba.size, "white")
            flat.paste(rgba, mask=rgba.getchannel("A"))
            flat.save(os.path.join(timg_dir, name), optimize=True)

    out = {
        "schema": 1,
        "bank": {"id": bank["id"], "title": bank["title"], "description": bank.get("description", ""),
                 "page_title": page_title(where) if where["kind"] != "exam" else None,
                 **where},
        "activities": activities,
        "images": images,
        "image_dir": os.path.relpath(timg_dir, bank_dir),
    }
    path = os.path.join(tdir, "bank.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    return path, where
