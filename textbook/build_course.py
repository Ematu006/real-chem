#!/usr/bin/env python3
"""
Build the Torus course for OpenStax Organic Chemistry: A Tenth Edition (McMurry).

Reads the book's CNXML source and the exercises saved by fetch_exercises.py,
and writes one organized tree:

    <out>/
      README.md
      chapters/chNN-<slug>/
        chapter.json                   sections, problem numbers -> activities
        sections/NN-<slug>/            source.cnxml, page.json, activities/*.json
        figures/                       the chapter's textbook figures
        exercises/                     exercises.json (OpenStax API) and images/
      front-and-back-matter/NN-<slug>/ preface and appendices, same layout
      units/<course>/<unit>/chNN-...   links to chapters (units.json)
      digest/                          the zip Torus ingests and its media manifest
      build-report.json

Image URLs in the pages point at the same relative paths under MEDIA_BASE, so
publishing is: copy the tree to the server, sync figures/ and exercises/images/
into the media bucket, ingest digest/*.zip. See README.md.

    python3 build_course.py                       # whole book
    python3 build_course.py --chapters 20 --out ~/.cache/torus-courses/build/pilot-ch20

Needs Pillow (for image widths); otherwise stdlib.
"""

import argparse
import copy
import hashlib
import html
import html.parser
import json
import os
import re
import shutil
import sys
import zipfile
from collections import Counter, OrderedDict

import xml.etree.ElementTree as ET

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.expanduser(os.environ.get("TORUS_COURSES_CACHE", "~/.cache/torus-courses"))
SRC = os.path.join(CACHE, "osbooks-organic-chemistry")
EXERCISES = os.path.join(CACHE, "exercises")
DEFAULT_OUT = os.path.join(CACHE, "build", "organic-chemistry")

# Site-relative, so the same content works on any Torus host whose proxy maps
# /torus-media to the media bucket (mojave and cloudcoresolutions both do).
MEDIA_BASE = "/torus-media/media/organic-chemistry"
SERVER_ROOT = "/home/josh/storage/torus/courses/organic-chemistry"
BOOK_URL = "https://openstax.org/details/books/organic-chemistry"
LICENSE_URL = "https://creativecommons.org/licenses/by-nc-sa/4.0/"

PROJECT_TITLE = "Organic Chemistry (McMurry, OpenStax 10e)"
PROJECT_DESCRIPTION = (
    "Organic Chemistry: A Tenth Edition by John McMurry, (c) 2023 Rice University "
    "(OpenStax), adapted for Torus by Joshua Hartman under CC BY-NC-SA 4.0. "
    "Access for free at openstax.org.")

MAX_IMG_WIDTH = 750          # Torus's content column
MAX_EXERCISE_IMG_WIDTH = 650

C = "{http://cnx.rice.edu/cnxml}"
MML = "{http://www.w3.org/1998/Math/MathML}"

# End-of-chapter sections that OpenStax's web reader shows as their own pages.
END_MATTER = OrderedDict([
    ("chemistry-matters", "chemistry-matters"),
    ("key-terms", "key-terms"),
    ("summary", "summary"),
    ("summary-reactions", "summary-of-reactions"),
    ("additional-problems", "additional-problems"),
])
END_MATTER_TITLES = {"key-terms": "Key Terms", "summary": "Summary",
                     "summary-reactions": "Summary of Reactions",
                     "additional-problems": "Additional Problems"}


def local(tag):
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""


def slugify(s, limit=60):
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("–", "-").replace("—", "-")
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s[:limit].rstrip("-") or "untitled"


def text_of(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def classes(el):
    return set((el.get("class") or "").split())


# ---------------------------------------------------------------------------
# Book structure and numbering
# ---------------------------------------------------------------------------

class Page:
    """One Torus page: a whole module, or one end-of-chapter section of one."""

    def __init__(self, pid, title, folder, module, element, kind):
        self.id = pid
        self.title = title
        self.folder = folder        # absolute output folder
        self.module = module        # source module id
        self.element = element      # <content> or the end-matter <section>
        self.kind = kind            # intro | section | end-matter | front | back
        self.activities = []


class Chapter:
    def __init__(self, number, title, modules):
        self.number = number
        self.title = title
        self.modules = modules
        self.slug = f"ch{number:02d}-{slugify(title, 48)}"
        self.pages = []
        self.problems = OrderedDict()   # "20-1" -> {nickname, page, activity}


class Book:
    def __init__(self, src, out, only_chapters):
        self.src = src
        self.out = out
        coll = ET.parse(os.path.join(src, "collections", "organic-chemistry.collection.xml")).getroot()
        self.chapters, self.front, self.back = [], [], []
        number = 0
        seen_chapter = False
        for node in coll.iter():
            tag = local(node.tag)
            if tag == "subcollection":
                number += 1
                seen_chapter = True
                title = node.find("{http://cnx.rice.edu/mdml}title").text
                mods = [m.get("document") for m in node.iter() if local(m.tag) == "module"]
                if not only_chapters or number in only_chapters:
                    self.chapters.append(Chapter(number, title, mods))
            elif tag == "module" and not self._inside_subcollection(coll, node):
                (self.back if seen_chapter else self.front).append(node.get("document"))
        self.include_matter = not only_chapters
        self.docs = {}
        self.labels = {}        # (module, id) -> "Figure 20.1" etc.
        self.module_page = {}   # module -> page id
        self.module_label = {}  # module -> "Section 20.1" / "Chapter 20"
        self.anchor_page = {}   # (module, id) -> page id, for end-matter sections
        self.problem_number = {}  # nickname -> (chapter, "20-1")
        self.pages = []
        self._index()

    @staticmethod
    def _inside_subcollection(coll, node):
        for sub in coll.iter():
            if local(sub.tag) == "subcollection" and any(n is node for n in sub.iter()):
                return True
        return False

    def doc(self, module):
        if module not in self.docs:
            self.docs[module] = ET.parse(os.path.join(self.src, "modules", module, "index.cnxml")).getroot()
        return self.docs[module]

    def _index(self):
        for ch in self.chapters:
            figs = tabs = exs = probs = 0
            sec_no = 0
            ch_dir = os.path.join(self.out, "chapters", ch.slug)
            end_pages = []
            for module in ch.modules:
                root = self.doc(module)
                content = root.find(C + "content")
                title = text_of(root.find(C + "title"))
                if "introduction" in classes(root):
                    folder = os.path.join(ch_dir, "sections", "00-why-this-chapter")
                    page = Page(f"p-ch{ch.number:02d}-00", f"{ch.number} {title}", folder,
                                module, content, "intro")
                    self.module_label[module] = f"Chapter {ch.number}"
                else:
                    sec_no += 1
                    folder = os.path.join(ch_dir, "sections", f"{sec_no:02d}-{slugify(title)}")
                    page = Page(f"p-ch{ch.number:02d}-{sec_no:02d}", f"{ch.number}.{sec_no} {title}",
                                folder, module, content, "section")
                    self.module_label[module] = f"Section {ch.number}.{sec_no}"
                ch.pages.append(page)
                self.module_page[module] = page.id

                for sec in content.iter(C + "section"):
                    cls = classes(sec) & set(END_MATTER)
                    if cls:
                        key = cls.pop()
                        t = sec.find(C + "title")
                        stitle = END_MATTER_TITLES.get(key) or ("Chemistry Matters: " + text_of(t) if t is not None else key)
                        end_pages.append((key, stitle, module, sec))

                for el in content.iter():
                    tag, eid = local(el.tag), el.get("id")
                    if tag == "figure" and "unnumbered" not in classes(el):
                        figs += 1
                        self.labels[(module, eid)] = f"Figure {ch.number}.{figs}"
                    elif tag == "table" and "unnumbered" not in classes(el):
                        tabs += 1
                        self.labels[(module, eid)] = f"Table {ch.number}.{tabs}"
                    elif tag == "example":
                        exs += 1
                        self.labels[(module, eid)] = f"Worked Example {ch.number}.{exs}"
                    elif tag == "exercise":
                        probs += 1
                        label = f"{ch.number}-{probs}"
                        self.labels[(module, eid)] = f"Problem {label}"
                        nick = embedded_exercise(el)
                        if nick:
                            self.problem_number[nick] = (ch, label)
                            ch.problems[label] = {"nickname": nick}

            # End matter follows the last section, in book order.
            n = sec_no
            for key, stitle, module, sec in end_pages:
                n += 1
                folder = os.path.join(ch_dir, "sections", f"{n:02d}-{END_MATTER[key] if key != 'chemistry-matters' else slugify(stitle)}")
                page = Page(f"p-ch{ch.number:02d}-{n:02d}", f"{ch.number} {stitle}", folder, module, sec, "end-matter")
                ch.pages.append(page)
                self.anchor_page[(module, sec.get("id"))] = page.id
                for el in sec.iter():
                    if el.get("id"):
                        self.anchor_page[(module, el.get("id"))] = page.id
            self.pages.extend(ch.pages)

        if self.include_matter:
            mdir = os.path.join(self.out, "front-and-back-matter")
            for i, module in enumerate(self.front + self.back):
                root = self.doc(module)
                title = text_of(root.find(C + "title"))
                kind = "front" if module in self.front else "back"
                if kind == "back" and "appendix" in classes(root):
                    letter = "ABCDEFGH"[self.back.index(module)]
                    title = f"Appendix {letter}: {title}"
                page = Page(f"p-matter-{i:02d}", title, os.path.join(mdir, f"{i:02d}-{slugify(title)}"),
                            module, root.find(C + "content"), kind)
                self.pages.append(page)
                self.module_page[module] = page.id
                self.module_label[module] = title

    def page_for(self, module, target=None):
        if target and (module, target) in self.anchor_page:
            return self.anchor_page[(module, target)]
        return self.module_page.get(module)


def embedded_exercise(exercise_el):
    for link in exercise_el.iter(C + "link"):
        url = link.get("url") or ""
        if "os-embed" in classes(link) and url.startswith("#exercise/"):
            return url.split("/", 1)[1]
    return None


# ---------------------------------------------------------------------------
# Content conversion
# ---------------------------------------------------------------------------

class Ids:
    def __init__(self, prefix):
        self.prefix, self.n = prefix, 0

    def __call__(self):
        self.n += 1
        return f"{self.prefix}{self.n}"


def leaf(text, marks):
    node = {"text": text}
    for m in marks:
        node[m] = True
    return node


def para(children, ids):
    return {"type": "p", "id": ids(), "children": children or [{"text": ""}]}


def tidy_inlines(nodes):
    """Collapse whitespace across text leaves; trim the ends of the run."""
    out = []
    for n in nodes:
        if "text" in n and set(n) <= {"text", "strong", "em", "sub", "sup", "term", "underline", "code", "mark"}:
            n = dict(n, text=re.sub(r"\s+", " ", n["text"]))
            if out and "text" in out[-1] and out[-1]["text"].endswith(" ") and n["text"].startswith(" "):
                n["text"] = n["text"][1:]
            if not n["text"]:
                continue
        out.append(n)
    while out and "text" in out[0] and not out[0]["text"].strip() and len(out[0]) == 1:
        out.pop(0)
    while out and "text" in out[-1] and not out[-1]["text"].strip() and len(out[-1]) == 1:
        out.pop()
    if out and "text" in out[0]:
        out[0] = dict(out[0], text=out[0]["text"].lstrip())
    if out and "text" in out[-1]:
        out[-1] = dict(out[-1], text=out[-1]["text"].rstrip())
    return glue_link_punctuation(out)


def glue_link_punctuation(nodes):
    """Move punctuation that follows a link into the link's text.

    Torus renders every link as `<a ...>…</a>` plus a newline, so "(Section 2.7)"
    shows as "(Section 2.7 )". Inside the link the space has nowhere to go.
    """
    out = list(nodes)
    for i in range(len(out) - 1):
        a, nxt = out[i], out[i + 1]
        if a.get("type") != "a" or "text" not in nxt:
            continue
        m = re.match(r"[)\].,;:!?]+", nxt["text"])
        if not m:
            continue
        marks = {k: v for k, v in nxt.items() if k != "text"}
        out[i] = dict(a, children=a["children"] + [dict(marks, text=m.group(0))])
        out[i + 1] = dict(nxt, text=nxt["text"][m.end():])
    return [n for n in out if "text" not in n or n["text"] or len(out) == 1]


def has_content(inlines):
    return any(("text" not in n) or n["text"].strip() for n in inlines)


def plain(nodes):
    """Text of inline nodes, for headings (text leaves only) and previews."""
    out = []
    for n in nodes:
        if "text" in n:
            out.append(n["text"])
        elif "children" in n:
            out.append(plain(n["children"]))
    return "".join(out)


def mathml_source(el):
    def esc(s):
        return html.escape(s, quote=False)

    def ser(e):
        tag = local(e.tag)
        if tag in ("annotation", "annotation-xml"):
            return ""
        if tag == "semantics":
            kids = [k for k in e if local(k.tag) not in ("annotation", "annotation-xml")]
            return ser(kids[0]) if kids else ""
        attrs = "".join(f' {k}="{html.escape(v)}"' for k, v in e.attrib.items() if "}" not in k)
        text = e.text or ""
        if tag not in ("mtext", "mi", "mn", "mo", "ms") and not text.strip():
            text = ""
        inner = esc(text)
        for k in e:
            inner += ser(k)
            tail = k.tail or ""
            if tail.strip():
                inner += esc(tail)
        return f"<{tag}{attrs}>{inner}</{tag}>"

    return ser(el)


class Converter:
    """Turns mixed content (CNXML or exercise HTML) into Torus block elements."""

    def __init__(self, build, page, ids):
        self.build = build
        self.page = page
        self.ids = ids

    # Subclasses: is_break, is_block, block(el, depth), inline(el, marks), title_text
    def flow(self, el, depth=1, marks=()):
        """Blocks from an element whose content mixes text, inline and block children."""
        out, run = [], []

        def flush():
            inl = tidy_inlines(run)
            if has_content(inl):
                out.append(para(inl, self.ids))
            run.clear()

        if el.text:
            run.append(leaf(el.text, marks))
        for child in el:
            if self.is_break(child):
                flush()
            elif self.is_block(child):
                flush()
                out.extend(self.block(child, depth))
            else:
                run.extend(self.inline(child, marks))
            if child.tail:
                run.append(leaf(child.tail, marks))
        flush()
        return out

    def inline_children(self, el, marks):
        out = []
        if el.text:
            out.append(leaf(el.text, marks))
        for child in el:
            out.extend(self.inline(child, marks))
            if child.tail:
                out.append(leaf(child.tail, marks))
        return out

    def image(self, src_path, alt, caption, kind, max_width, url_rel, block=True):
        """Copy an image into the tree; return the img element."""
        if not src_path or not os.path.exists(src_path):
            self.build.warn("missing-image", f"{self.page.id}: {src_path}")
            return [] if block else [leaf(f"[missing image: {alt}]", ())]
        dest = os.path.join(self.build.out, url_rel)
        self.build.add_media(src_path, dest, url_rel)
        width = min(self.build.image_width(src_path), max_width)
        node = {"type": "img" if block else "img_inline", "id": self.ids(),
                "src": f"{MEDIA_BASE}/{url_rel}", "alt": alt or "", "width": width,
                "children": [{"text": ""}]}
        if block and caption:
            node["caption"] = [para(caption, self.ids)]
        return [node] if block else [node]


class CnxmlConverter(Converter):
    BLOCKS = {"para", "figure", "list", "table", "equation", "note", "quote", "section",
              "example", "exercise", "title", "media", "subfigure", "problem", "solution", "commentary"}

    def __init__(self, build, page, ids, chapter):
        super().__init__(build, page, ids)
        self.chapter = chapter
        self.module = page.module

    def is_break(self, el):
        return local(el.tag) == "newline"

    def is_block(self, el):
        tag = local(el.tag)
        if tag == "media":
            return el.get("display") != "inline"
        return tag in self.BLOCKS

    # -- blocks ------------------------------------------------------------
    def block(self, el, depth):
        tag = local(el.tag)
        fn = getattr(self, "b_" + tag, None)
        if fn:
            return fn(el, depth)
        self.build.warn("unknown-block", f"{self.page.id}: <{tag}>")
        return self.flow(el, depth)

    def b_para(self, el, depth):
        return self.flow(el, depth)

    def b_title(self, el, depth):
        inl = tidy_inlines(self.inline_children(el, ("strong",)))
        return [para(inl, self.ids)] if has_content(inl) else []

    def heading(self, title_el, depth):
        # Heading children must be text leaves; marks (sub, sup, em) are fine.
        kids = []
        for n in tidy_inlines(self.inline_children(title_el, ())):
            kids.append(n if "text" in n else {"text": plain([n]) or ""})
        level = "h2" if depth <= 1 else "h3" if depth == 2 else "h4"
        return {"type": level, "id": self.ids(), "children": kids or [{"text": ""}]}

    def b_section(self, el, depth):
        out = []
        t = el.find(C + "title")
        # A section's "Problems" become Learn by Doing groups, which carry their own label.
        if t is not None and "section-exercises" not in classes(el):
            out.append(self.heading(t, depth))
        for child in el:
            if local(child.tag) == "title":
                continue
            if self.is_block(child):
                out.extend(self.block(child, depth + 1))
            else:
                inl = tidy_inlines(self.inline(child, ()))
                if has_content(inl):
                    out.append(para(inl, self.ids))
        return out

    def b_figure(self, el, depth):
        label = self.build.labels.get((self.module, el.get("id")))
        cap_el = el.find(C + "caption")
        caption = []
        if label:
            caption.append(leaf(label + " ", ("strong",)))
        if cap_el is not None:
            caption.extend(self.inline_children(cap_el, ()))
        caption = tidy_inlines(caption)
        out = []
        medias = [m for m in el.iter(C + "media")]
        for i, media in enumerate(medias):
            out.extend(self.media_block(media, caption if i == len(medias) - 1 else None))
        return out

    def b_media(self, el, depth):
        return self.media_block(el, None)

    def media_block(self, media, caption, block=True):
        img = media.find(C + "image")
        if img is None:
            self.build.warn("media-without-image", f"{self.page.id}")
            return []
        name = os.path.basename(img.get("src"))
        path = os.path.join(self.build.src, "media", name)
        rel = os.path.relpath(os.path.join(self.page_root(), "figures", name), self.build.out)
        return self.image(path, media.get("alt"), caption, "figure", MAX_IMG_WIDTH, rel, block)

    def page_root(self):
        if self.chapter:
            return os.path.join(self.build.out, "chapters", self.chapter.slug)
        return self.page.folder

    def b_list(self, el, depth):
        ordered = el.get("list-type") == "enumerated"
        if ordered:
            style = {"arabic": "decimal", "lower-alpha": "lower-alpha", "upper-alpha": "upper-alpha",
                     "lower-roman": "lower-roman", "upper-roman": "upper-roman"}.get(el.get("number-style"), "decimal")
        else:
            style = "none" if el.get("bullet-style") == "none" else "disc"
        items = []
        for item in el.findall(C + "item"):
            kids = self.flow(item, depth)
            items.append({"type": "li", "id": self.ids(), "children": kids or [para([], self.ids)]})
        out = []
        t = el.find(C + "title")
        if t is not None:
            out.append(para([leaf(text_of(t), ("strong",))], self.ids))
        if items:
            out.append({"type": "ol" if ordered else "ul", "id": self.ids(), "style": style, "children": items})
        return out

    def b_equation(self, el, depth):
        maths = el.findall(MML + "math")
        if maths:
            return [{"type": "formula", "id": self.ids(), "subtype": "mathml",
                     "src": mathml_source(m), "children": [{"text": ""}]} for m in maths]
        return self.flow(el, depth)

    def b_note(self, el, depth):
        return self.flow(el, depth)

    def b_quote(self, el, depth):
        kids = self.flow(el, depth)
        return [{"type": "blockquote", "id": self.ids(), "children": kids}] if kids else []

    def b_subfigure(self, el, depth):
        return self.b_figure(el, depth)

    def b_problem(self, el, depth):
        return self.flow(el, depth)

    b_solution = b_commentary = b_problem

    def b_example(self, el, depth):
        # Returned as a marker; Page conversion turns it into a group.
        label = self.build.labels.get((self.module, el.get("id")), "Worked Example")
        t = el.find(C + "title")
        head = [leaf(label, ("strong",))]
        if t is not None:
            head.append(leaf(" " + text_of(t), ("strong",)))
        body = [para(head, self.ids)]
        for child in el:
            if local(child.tag) == "title":
                continue
            if self.is_block(child):
                body.extend(self.block(child, depth + 1))
            else:
                inl = tidy_inlines(self.inline(child, ()))
                if has_content(inl):
                    body.append(para(inl, self.ids))
        return [{"__group__": "example", "children": body}]

    def b_exercise(self, el, depth):
        return [{"__exercise__": el}]

    def b_table(self, el, depth):
        label = self.build.labels.get((self.module, el.get("id")))
        cap = []
        if label:
            cap.append(leaf(label + " ", ("strong",)))
        t = el.find(C + "title")
        if t is not None:
            cap.extend(self.inline_children(t, ()))
        c = el.find(C + "caption")
        if c is not None:
            cap.append(leaf(" ", ()))
            cap.extend(self.inline_children(c, ()))
        cap = tidy_inlines(cap)
        rows = []
        for tgroup in el.findall(C + "tgroup"):
            # colnum is "3" almost everywhere, but one table writes "col3".
            colnum = {}
            for i, cs in enumerate(tgroup.findall(C + "colspec"), 1):
                digits = re.sub(r"\D", "", cs.get("colnum") or "")
                colnum[cs.get("colname")] = int(digits) if digits else i
            for part in tgroup:
                ptag = local(part.tag)
                if ptag not in ("thead", "tbody", "tfoot"):
                    continue
                for row in part.findall(C + "row"):
                    cells = []
                    for entry in row.findall(C + "entry"):
                        cell = {"type": "th" if ptag == "thead" else "td", "id": self.ids()}
                        if entry.get("namest") and entry.get("nameend"):
                            span = colnum.get(entry.get("nameend"), 0) - colnum.get(entry.get("namest"), 0) + 1
                            if span > 1:
                                cell["colspan"] = span
                        if entry.get("morerows"):
                            cell["rowspan"] = int(entry.get("morerows")) + 1
                        if entry.get("align") in ("left", "center", "right"):
                            cell["align"] = entry.get("align")
                        cell["children"] = self.flow(entry, depth) or [para([], self.ids)]
                        cells.append(cell)
                    rows.append({"type": "tr", "id": self.ids(), "children": cells})
        table = {"type": "table", "id": self.ids(),
                 "border": "hidden" if "unstyled" in classes(el) else "solid",
                 "rowstyle": "plain", "children": rows}
        if cap:
            table["caption"] = [para(cap, self.ids)]
        return [table]

    # -- inlines -----------------------------------------------------------
    def inline(self, el, marks):
        tag = local(el.tag)
        if el.tag.startswith(MML):
            if tag == "math":
                return [{"type": "formula_inline", "id": self.ids(), "subtype": "mathml",
                         "src": mathml_source(el), "children": [{"text": ""}]}]
            return [leaf(text_of(el), marks)]
        if tag == "emphasis":
            effect = el.get("effect", "italics")
            mark = {"bold": "strong", "italics": "em", "underline": "underline"}.get(effect)
            return self.inline_children(el, marks + ((mark,) if mark else ()))
        if tag in ("sub", "sup"):
            return self.inline_children(el, marks + (tag,))
        if tag == "term":
            return self.inline_children(el, marks + ("term",))
        if tag in ("span", "label", "foreign", "cite", "code"):
            return self.inline_children(el, marks)
        if tag == "link":
            return self.link(el, marks)
        if tag == "media":
            return self.media_block(el, None, block=False)
        if tag == "newline":
            return [leaf(" ", marks)]
        self.build.warn("unknown-inline", f"{self.page.id}: <{tag}>")
        return self.inline_children(el, marks)

    def link(self, el, marks):
        kids = tidy_inlines(self.inline_children(el, marks))
        url, doc, target = el.get("url"), el.get("document"), el.get("target-id")
        if "os-embed" in classes(el):
            return []
        if url and not url.startswith("#"):
            return [{"type": "a", "id": self.ids(), "href": url,
                     "children": kids or [leaf(url, marks)]}]
        module = doc or self.module
        if not has_content(kids):
            label = self.build.labels.get((module, target)) if target else None
            label = label or self.build.module_label.get(module) or "this section"
            kids = [leaf(label, marks)]
        page_id = self.build.page_for(module, target)
        if doc and page_id and page_id != self.page.id:
            return [{"type": "a", "id": self.ids(), "idref": page_id, "children": kids}]
        if doc and not page_id:
            self.build.warn("link-outside-build", f"{self.page.id} -> {doc}")
        return kids


class HtmlTree(html.parser.HTMLParser):
    """Exercise HTML -> ElementTree elements, so the same flow logic applies."""
    VOID = {"img", "br", "hr", "input", "col"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = ET.Element("root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        el = ET.SubElement(self.stack[-1], tag, {k: v or "" for k, v in attrs})
        if tag not in self.VOID:
            self.stack.append(el)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        cur = self.stack[-1]
        if len(cur):
            cur[-1].tail = (cur[-1].tail or "") + data
        else:
            cur.text = (cur.text or "") + data

    @classmethod
    def parse(cls, source):
        p = cls()
        p.feed(source or "")
        p.close()
        return p.root


class HtmlConverter(Converter):
    BLOCKS = {"p", "div", "figure", "figcaption", "ul", "ol", "table", "img", "blockquote",
              "h1", "h2", "h3", "h4", "h5", "h6", "li", "thead", "tbody", "tr"}

    def __init__(self, build, page, ids, chapter):
        super().__init__(build, page, ids)
        self.chapter = chapter

    def is_break(self, el):
        return el.tag in ("br", "hr")

    def is_block(self, el):
        return el.tag in self.BLOCKS

    def block(self, el, depth):
        tag = el.tag
        if tag in ("p", "div", "figure", "figcaption", "blockquote", "li", "h1", "h2", "h3", "h4", "h5", "h6"):
            return self.flow(el, depth)
        if tag == "img":
            return self.img(el, block=True)
        if tag in ("ul", "ol"):
            items = [{"type": "li", "id": self.ids(), "children": self.flow(li, depth) or [para([], self.ids)]}
                     for li in el if li.tag == "li"]
            return [{"type": tag, "id": self.ids(), "style": "decimal" if tag == "ol" else "disc",
                     "children": items}] if items else []
        if tag in ("table", "thead", "tbody", "tr"):
            rows = [tr for tr in el.iter("tr")]
            out_rows = []
            for tr in rows:
                cells = []
                for cell in tr:
                    if cell.tag not in ("td", "th"):
                        continue
                    node = {"type": cell.tag, "id": self.ids(),
                            "children": self.flow(cell, depth) or [para([], self.ids)]}
                    for a in ("colspan", "rowspan"):
                        if (cell.get(a) or "").isdigit() and int(cell.get(a)) > 1:
                            node[a] = int(cell.get(a))
                    cells.append(node)
                out_rows.append({"type": "tr", "id": self.ids(), "children": cells})
            return [{"type": "table", "id": self.ids(), "border": "solid", "rowstyle": "plain",
                     "children": out_rows}] if out_rows else []
        return self.flow(el, depth)

    def img(self, el, block):
        url = el.get("src") or ""
        name = self.build.exercise_images.get(url)
        if not name:
            self.build.warn("unmapped-exercise-image", f"{self.page.id}: {url}")
            return [] if block else []
        path = os.path.join(EXERCISES, "images", name)
        rel = os.path.relpath(os.path.join(self.build.out, "chapters", self.chapter.slug,
                                           "exercises", "images", name), self.build.out)
        return self.image(path, el.get("alt"), None, "exercise", MAX_EXERCISE_IMG_WIDTH, rel, block)

    def inline(self, el, marks):
        tag = el.tag
        mark = {"b": "strong", "strong": "strong", "i": "em", "em": "em", "sub": "sub",
                "sup": "sup", "u": "underline", "code": "code"}.get(tag)
        if mark:
            return self.inline_children(el, marks + (mark,))
        if tag == "a" and el.get("href", "").startswith("http"):
            kids = tidy_inlines(self.inline_children(el, marks))
            return [{"type": "a", "id": self.ids(), "href": el.get("href"),
                     "children": kids or [leaf(el.get("href"), marks)]}]
        if tag in ("td", "th"):
            return self.inline_children(el, marks)
        return self.inline_children(el, marks)


# ---------------------------------------------------------------------------
# Pages and activities
# ---------------------------------------------------------------------------

class PageWriter:
    """Accumulates blocks into Torus top-level items: content, groups, activity refs."""

    def __init__(self, ids):
        self.ids = ids
        self.items = []
        self.blocks = []

    def flush(self):
        if self.blocks:
            self.items.append({"type": "content", "id": self.ids(), "children": self.blocks})
            self.blocks = []

    def add(self, blocks, on_exercise):
        for b in blocks:
            if "__group__" in b:
                self.flush()
                inner = PageWriter(self.ids)
                inner.add(b["children"], on_exercise)
                inner.flush()
                self.items.append({"type": "group", "id": self.ids(), "layout": "vertical",
                                   "purpose": b["__group__"], "children": inner.items})
            elif "__exercise__" in b:
                result = on_exercise(b["__exercise__"])
                if result.get("activity"):
                    # Interactive textbook problems are Learn by Doing, as in REAL Chem;
                    # consecutive ones share one group.
                    self.flush()
                    ref = {"type": "activity-reference", "id": self.ids(),
                           "activity_id": result["activity"], "children": []}
                    last = self.items[-1] if self.items else None
                    if last and last.get("purpose") == "learnbydoing":
                        last["children"].append(ref)
                    else:
                        self.items.append({"type": "group", "id": self.ids(), "layout": "vertical",
                                           "purpose": "learnbydoing", "children": [ref]})
                else:
                    self.blocks.extend(result["blocks"])
            else:
                self.blocks.append(b)


def attribution(ids):
    return {"type": "content", "id": ids(), "children": [
        para(glue_link_punctuation([
            leaf("Access for free at ", ()),
            {"type": "a", "id": ids(), "href": "https://openstax.org",
             "children": [leaf("openstax.org", ())]},
            leaf(".", ())]), ids),
        para([leaf("Adapted from ", ("em",)),
              {"type": "a", "id": ids(), "href": BOOK_URL,
               "children": [leaf("Organic Chemistry: A Tenth Edition", ("em",))]},
              leaf(" by John McMurry, © 2023 Rice University (OpenStax), licensed ", ("em",)),
              {"type": "a", "id": ids(), "href": LICENSE_URL,
               "children": [leaf("CC BY-NC-SA 4.0", ("em",))]},
              leaf(". Adapted for Torus by Joshua Hartman: reformatted, and problems with "
                   "published solutions made interactive.", ("em",))], ids),
    ]}


class Build:
    def __init__(self, out, only_chapters):
        self.out = out
        self.src = SRC
        self.book = Book(SRC, out, only_chapters)
        self.labels = self.book.labels
        self.module_label = self.book.module_label
        self.page_for = self.book.page_for
        with open(os.path.join(EXERCISES, "exercises.json")) as f:
            self.exercises = json.load(f)
        with open(os.path.join(EXERCISES, "images.json")) as f:
            self.exercise_images = json.load(f)
        self.media = OrderedDict()     # rel path -> manifest entry
        self.warnings = Counter()
        self.warning_examples = {}
        self.resources = []            # (digest id, json)
        self._widths = {}
        self.stats = Counter()

    def warn(self, kind, detail):
        self.warnings[kind] += 1
        self.warning_examples.setdefault(kind, [])
        if len(self.warning_examples[kind]) < 8:
            self.warning_examples[kind].append(detail)

    def image_width(self, path):
        if path not in self._widths:
            with Image.open(path) as im:
                self._widths[path] = im.size[0]
        return self._widths[path]

    def add_media(self, src_path, dest, rel):
        if rel in self.media:
            return
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if not os.path.exists(dest) or os.path.getsize(dest) != os.path.getsize(src_path):
            shutil.copy2(src_path, dest)
        with open(src_path, "rb") as f:
            data = f.read()
        ext = os.path.splitext(rel)[1].lower()
        self.media[rel] = {"name": os.path.basename(rel), "url": f"{MEDIA_BASE}/{rel}",
                           "fileSize": len(data),
                           "mimeType": {".png": "image/png", ".gif": "image/gif",
                                        ".svg": "image/svg+xml"}.get(ext, "image/jpeg"),
                           "md5": hashlib.md5(data).hexdigest().upper()}

    # -- exercises -------------------------------------------------------
    def exercise(self, el, page, ids, chapter):
        nick = embedded_exercise(el)
        label = self.labels.get((page.module, el.get("id")), "Problem")
        if chapter is None:
            self.warn("exercise-outside-chapter", f"{page.id}: {nick}")
            return {"blocks": []}
        if not nick:
            conv = CnxmlConverter(self, page, ids, chapter)
            return {"blocks": [para([leaf(label, ("strong",))], ids)] + conv.flow(el)}
        ex = self.exercises.get(nick)
        if not ex:
            self.warn("missing-exercise", f"{page.id}: {nick}")
            return {"blocks": [para([leaf(label + " (not available)", ("strong",))], ids)]}
        conv = HtmlConverter(self, page, ids, chapter)
        questions = ex.get("questions", [])
        multi = len(questions) > 1
        stem = [para([leaf(label, ("strong",))], ids)]
        stem += conv.flow(HtmlTree.parse(ex.get("stimulus_html")))
        solution = [para([leaf("Solution", ("strong",))], ids)]
        has_solution = False
        for i, q in enumerate(questions):
            part = conv.flow(HtmlTree.parse(q.get("stem_html")))
            if multi:
                part = prefix_label(part, f"({'abcdefghijklmnopqrstuvwxyz'[i]}) ", ids)
            stem += part
            sols = [s.get("content_html") for s in q.get("collaborator_solutions", []) if s.get("content_html")]
            for s in sols:
                has_solution = True
                sb = conv.flow(HtmlTree.parse(s))
                if multi:
                    sb = prefix_label(sb, f"({'abcdefghijklmnopqrstuvwxyz'[i]}) ", ids)
                solution += sb
        info = chapter.problems.setdefault(label.replace("Problem ", ""), {"nickname": nick})
        info["page"] = page.id
        if not has_solution:
            self.stats["problems-static"] += 1
            info["activity"] = None
            return {"blocks": stem}
        aid = f"sa-ch{chapter.number:02d}-p{int(label.rsplit('-', 1)[1]):03d}"
        info["activity"] = aid
        self.stats["problems-interactive"] += 1
        activity = short_answer(aid, label, stem, solution, ids)
        page.activities.append(activity)
        return {"activity": aid}

    # -- pages -------------------------------------------------------------
    def convert_page(self, page, chapter):
        ids = Ids("e")
        conv = CnxmlConverter(self, page, ids, chapter)
        writer = PageWriter(ids)
        if page.kind == "end-matter":
            blocks = conv.b_section(page.element, 1)
            if blocks and blocks[0]["type"] == "h2":
                blocks = blocks[1:]       # the page title already says it
            if "additional-problems" in classes(page.element):
                blocks = [promote_subheading(b, ids) for b in blocks]
        else:
            blocks = []
            for child in page.element:
                if local(child.tag) == "section" and classes(child) & set(END_MATTER):
                    continue
                if conv.is_block(child):
                    blocks.extend(conv.block(child, 1))
                else:
                    inl = tidy_inlines(conv.inline(child, ()))
                    if has_content(inl):
                        blocks.append(para(inl, ids))
        writer.add(blocks, lambda el: self.exercise(el, page, ids, chapter))
        writer.flush()
        writer.items.append(attribution(ids))
        resource = {"type": "Page", "id": page.id, "title": page.title, "objectives": [], "tags": [],
                    "isGraded": False, "content": {"version": "0.1.0", "model": writer.items}}
        self.write_page(page, resource)

    def write_page(self, page, resource):
        os.makedirs(page.folder, exist_ok=True)
        if page.kind == "end-matter":
            source = ET.tostring(page.element, encoding="unicode")
        else:
            with open(os.path.join(self.src, "modules", page.module, "index.cnxml")) as f:
                source = f.read()
        with open(os.path.join(page.folder, "source.cnxml"), "w") as f:
            f.write(source)
        dump(resource, os.path.join(page.folder, "page.json"))
        self.resources.append((page.id, resource))
        if page.activities:
            adir = os.path.join(page.folder, "activities")
            os.makedirs(adir, exist_ok=True)
            for a in page.activities:
                dump(a, os.path.join(adir, a["id"] + ".json"))
                self.resources.append((a["id"], a))
        self.stats["pages"] += 1

    def run(self):
        if os.path.isdir(os.path.join(self.out, "chapters")):
            shutil.rmtree(os.path.join(self.out, "chapters"))
        for d in ("front-and-back-matter", "units", "digest"):
            if os.path.isdir(os.path.join(self.out, d)):
                shutil.rmtree(os.path.join(self.out, d))
        for ch in self.book.chapters:
            for page in ch.pages:
                self.convert_page(page, ch)
            self.write_chapter(ch)
        for page in self.book.pages:
            if page.kind in ("front", "back"):
                self.convert_page(page, None)
        self.write_units()
        self.write_digest()
        self.write_report()

    def write_chapter(self, ch):
        cdir = os.path.join(self.out, "chapters", ch.slug)
        nicks = [p["nickname"] for p in ch.problems.values()]
        exdir = os.path.join(cdir, "exercises")
        os.makedirs(exdir, exist_ok=True)
        dump({n: self.exercises[n] for n in nicks if n in self.exercises},
             os.path.join(exdir, "exercises.json"))
        dump({"number": ch.number, "title": ch.title, "folder": ch.slug,
              "pages": [{"id": p.id, "title": p.title,
                         "folder": os.path.relpath(p.folder, cdir), "module": p.module}
                        for p in ch.pages],
              "problems": ch.problems}, os.path.join(cdir, "chapter.json"))

    def write_units(self):
        with open(os.path.join(HERE, "units.json")) as f:
            courses = json.load(f)
        by_number = {ch.number: ch for ch in self.book.chapters}
        for course, spec in courses.items():
            for unit in spec["units"]:
                udir = os.path.join(self.out, "units", course, unit["slug"])
                os.makedirs(udir, exist_ok=True)
                present = []
                for n in unit["chapters"]:
                    ch = by_number.get(n)
                    if not ch:
                        continue
                    link = os.path.join(udir, ch.slug)
                    target = os.path.relpath(os.path.join(self.out, "chapters", ch.slug), udir)
                    try:
                        os.symlink(target, link)
                    except OSError:
                        # Windows without symlink privilege: unit.json lists the
                        # chapters anyway, so a text pointer is enough.
                        with open(link + ".link", "w", encoding="utf-8") as f:
                            f.write(target.replace(os.sep, "/") + "\n")
                    present.append(ch.slug)
                dump({"course": spec["title"], "unit": unit["title"], "chapters": present},
                     os.path.join(udir, "unit.json"))

    def hierarchy(self):
        children = []
        ch_by_page = {p.id: ch for ch in self.book.chapters for p in ch.pages}
        done = set()
        for page in self.book.pages:
            ch = ch_by_page.get(page.id)
            if ch is None:
                children.append({"type": "item", "idref": page.id})
            elif ch.number not in done:
                done.add(ch.number)
                children.append({"type": "container", "id": f"ch{ch.number:02d}", "title": ch.title,
                                 "children": [{"type": "item", "idref": p.id} for p in ch.pages]})
        # Front matter first, back matter last.
        front = [c for c in children if c["type"] == "item" and c["idref"] in
                 {p.id for p in self.book.pages if p.kind == "front"}]
        back = [c for c in children if c["type"] == "item" and c not in front]
        chapters = [c for c in children if c["type"] == "container"]
        return {"type": "Hierarchy", "id": "",
                "children": front + chapters + back +
                [{"type": "labels", "unit": "Chapter", "module": "Module", "section": "Section"}]}

    def write_digest(self):
        ddir = os.path.join(self.out, "digest")
        os.makedirs(ddir, exist_ok=True)
        name = os.path.basename(os.path.normpath(self.out))
        manifest = {"type": "MediaManifest", "mediaItems": list(self.media.values())}
        project = {"type": "Manifest", "title": PROJECT_TITLE, "description": PROJECT_DESCRIPTION,
                   "attributes": {"learning_language": "en"}}
        dump(manifest, os.path.join(ddir, "_media-manifest.json"))
        ids = [rid for rid, _ in self.resources]
        dupes = [i for i, n in Counter(ids).items() if n > 1]
        if dupes:
            raise SystemExit(f"duplicate resource ids: {dupes[:5]}")
        zpath = os.path.join(ddir, f"{name}-digest.zip")
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("_project.json", json.dumps(project, ensure_ascii=False))
            z.writestr("_hierarchy.json", json.dumps(self.hierarchy(), ensure_ascii=False))
            z.writestr("_media-manifest.json", json.dumps(manifest, ensure_ascii=False))
            for rid, res in self.resources:
                z.writestr(f"{rid}.json", json.dumps(res, ensure_ascii=False))
        self.stats["media"] = len(self.media)
        self.stats["digest-bytes"] = os.path.getsize(zpath)

    def write_report(self):
        report = {"stats": dict(self.stats), "warnings": dict(self.warnings),
                  "warning_examples": self.warning_examples,
                  "chapters": [ch.number for ch in self.book.chapters]}
        dump(report, os.path.join(self.out, "build-report.json"))
        write_readme(self)
        print(json.dumps(report["stats"], indent=1))
        if self.warnings:
            print("warnings:", json.dumps(dict(self.warnings), indent=1))


def prefix_label(blocks, label, ids):
    """Put '(a) ' at the start of the first paragraph of a part, or add one."""
    blocks = copy.deepcopy(blocks)
    if blocks and blocks[0]["type"] == "p":
        blocks[0]["children"] = [leaf(label, ("strong",))] + blocks[0]["children"]
        return blocks
    return [para([leaf(label, ("strong",))], ids)] + blocks


def promote_subheading(block, ids):
    """Additional Problems groups its problems under bold paragraphs; make them h3."""
    if block.get("type") == "p":
        kids = [k for k in block["children"] if "text" not in k or k["text"].strip()]
        if kids and all(k.get("strong") and "text" in k for k in kids):
            return {"type": "h3", "id": ids(), "children": [{"text": plain(kids).strip()}]}
    return block


def short_answer(aid, label, stem, solution, ids):
    preview = re.sub(r"\s+", " ", plain([n for b in stem for n in b.get("children", [])]))[:200]
    return {
        "type": "Activity", "id": aid, "subType": "oli_short_answer", "title": label,
        "objectives": {"1": []}, "tags": [],
        "content": {
            "stem": {"id": f"{aid}-stem", "content": stem},
            "inputType": "textarea",
            "authoring": {
                "parts": [{
                    "id": "1", "scoringStrategy": "average", "gradingApproach": "automatic",
                    "responses": [
                        {"id": f"{aid}-r1", "rule": "input like {\\S}", "score": 1, "correct": True,
                         "feedback": {"id": f"{aid}-f1", "content": solution}},
                        {"id": f"{aid}-r2", "rule": "input like {.*}", "score": 0,
                         "feedback": {"id": f"{aid}-f2", "content": [para([leaf(
                             "Write your answer first, then submit to see the solution.", ())], ids)]}},
                    ],
                    "hints": [{"id": f"{aid}-h{i}", "content": [para([], ids)]} for i in (1, 2, 3)],
                }],
                "transformations": [],
                "previewText": preview,
            },
        },
    }


def dump(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)


def write_readme(build):
    s = build.stats
    chapters = "\n".join(f"| {ch.number} | `chapters/{ch.slug}/` | {ch.title} | {len(ch.pages)} | "
                         f"{len(ch.problems)} |" for ch in build.book.chapters)
    text = f"""# Organic Chemistry (McMurry, OpenStax 10e) for Torus

Built by `~/mirror/apps/Torus/courses/organic-chemistry/build_course.py` from OpenStax's
source (github.com/openstax/osbooks-organic-chemistry) and the OpenStax Exercises API.
Do not edit files here by hand: they are regenerated by the build.

**License.** *Organic Chemistry: A Tenth Edition* by John McMurry, (c) 2023 Rice University,
is licensed CC BY-NC-SA 4.0 ({LICENSE_URL}). This adaptation (reformatted for Torus,
problems with published solutions made interactive) is by Joshua Hartman and is shared
under the same license. Every page ends with the attribution OpenStax requires:
"Access for free at openstax.org." The OpenStax name, logo and covers are trademarks and are
not used.

## Layout

```
chapters/chNN-<slug>/
  chapter.json          pages and their folders; problem numbers ("20-21") -> page and activity
  sections/NN-<slug>/   source.cnxml (OpenStax source), page.json (Torus page),
                        activities/*.json (interactive problems on that page)
  figures/              textbook figures used in the chapter
  exercises/            exercises.json (problems and solutions as OpenStax publishes them)
                        and images/
front-and-back-matter/  preface and appendices
units/<course>/<unit>/  links to the chapters each unit covers (from units.json)
digest/                 <name>-digest.zip, the file Torus ingests; _media-manifest.json
build-report.json       counts and conversion warnings
```

Section folders are numbered in book order: `00` is "Why This Chapter?", `01`... are the
numbered sections, then Chemistry Matters, Key Terms, Summary, Summary of Reactions and
Additional Problems.

Images are served from the Torus media bucket at the same paths:
`{MEDIA_BASE}/chapters/chNN-<slug>/figures/<file>`.

## Contents

{s['pages']} pages, {s['problems-interactive']} interactive problems (published solution shown
after the student answers), {s['problems-static']} problems shown as text (OpenStax publishes no
solution), {s['media']} images.

| Ch | Folder | Title | Pages | Problems |
|---|---|---|---|---|
{chapters}
"""
    with open(os.path.join(build.out, "README.md"), "w") as f:
        f.write(text)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chapters", help="comma-separated chapter numbers (default: all)")
    ap.add_argument("--out", default=DEFAULT_OUT)
    args = ap.parse_args()
    only = {int(x) for x in args.chapters.split(",")} if args.chapters else None
    out = os.path.abspath(os.path.expanduser(args.out))
    Build(out, only).run()
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
