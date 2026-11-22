#!/usr/bin/env python3
"""
Extract questions 1-50 from the SU-24 CHEM 8C final exam key into
(a) a JSON manifest with the correct answer for each, and
(b) one cropped PNG per question.

The exam is almost entirely drawn structures: the PDF text layer contains only
the question numbers and the bare answer letters, so the chemistry lives in
images. Rather than re-drawing ~250 structures by hand (and risking
transcription errors), each question is cropped from the page exactly as
printed, and the Canvas item then offers a/b/c/d/e as the choices.

The correct answer is recovered from the font: the key bolds either the answer
letter or the answer text (Arial-BoldMT vs ArialMT). Bold that appears before
any answer letter belongs to the stem (e.g. the emphasised word "minor") and is
ignored.

    python3 extract_final_exam.py
"""

import json
import os
import re

import pymupdf
from PIL import Image

# Answers come from the KEY (it bolds the correct choice); the images are
# cropped from the BLANK exam so students never see the answer highlighted.
KEY_PDF = ("/home/josh/mirror/teaching/UCR/SU_24/CHEM_8C/exams/"
           "CHEM_8C_SU_24 Final Exam_KEY .pdf")
BLANK_PDF = ("/home/josh/mirror/teaching/UCR/SU_24/CHEM_8C/exams/"
             "CHEM_8C_SU_24 Final Exam .pdf")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "final_exam_figures")
MANIFEST = os.path.join(HERE, "final_exam_manifest.json")

DPI = 300
LAST_Q = 50
LABEL = re.compile(r"^([a-e])(?:[).]|$)")


def collect_spans(doc):
    spans = []
    for pi, page in enumerate(doc):
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for s in line["spans"]:
                    if s["text"].strip():
                        spans.append({
                            "p": pi, "y": round(s["bbox"][1], 1),
                            "x": round(s["bbox"][0], 1),
                            "t": s["text"].strip(),
                            "bold": "Bold" in s["font"],
                        })
    spans.sort(key=lambda s: (s["p"], s["y"], s["x"]))
    return spans


def find_questions(spans):
    """Question numbers appear as '12)' or '12.' in the left margin."""
    seen, out = set(), []
    for s in spans:
        m = re.match(r"^(\d{1,2})[).]", s["t"])
        if m and s["x"] < 130:
            n = int(m.group(1))
            if n not in seen:
                seen.add(n)
                out.append({"n": n, "page": s["p"], "y": s["y"]})
    return out


def resolve_answers(questions, spans):
    """
    Walk each question in reading order, tracking the current answer letter.
    A bold span is attributed to whichever letter most recently preceded it;
    bold before any letter is stem emphasis and is skipped.
    """
    for i, q in enumerate(questions):
        nxt = questions[i + 1] if i + 1 < len(questions) else {"page": 10 ** 9, "y": 0}
        cur, marked, letters = None, set(), set()
        for s in spans:
            if (s["p"], s["y"]) < (q["page"], q["y"]):
                continue
            if (s["p"], s["y"]) >= (nxt["page"], nxt["y"]):
                continue
            m = LABEL.match(s["t"])
            if m and len(s["t"]) < 95:
                cur = m.group(1)
                letters.add(cur)
                if s["bold"]:
                    marked.add(cur)
            elif s["bold"] and cur:
                marked.add(cur)
        q["letters"] = sorted(letters)
        q["ans"] = sorted(marked)
    return questions


def neutralize_bold(doc):
    """
    The blank exam is not perfectly clean: a handful of answer letters were
    left bold when the key was stripped (Q33, 36, 37, 39, 41), which would give
    the answer away in the cropped image. Redact each stray bold span and
    reprint the same text in a regular weight.
    """
    fixed = 0
    for page in doc:
        targets = []
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for sp in l["spans"]:
                    t = sp["text"].strip()
                    if "Bold" in sp["font"] and t and t != "Chem 8C Final Exam":
                        targets.append((pymupdf.Rect(sp["bbox"]), sp["text"],
                                        sp["origin"], sp["size"]))
        if not targets:
            continue
        for rect, _, _, _ in targets:
            page.add_redact_annot(rect, fill=(1, 1, 1))
        page.apply_redactions()
        for _, text, origin, size in targets:
            page.insert_text(origin, text, fontname="helv", fontsize=size,
                             color=(0, 0, 0))
            fixed += 1
    return fixed


def mask_question_numbers(doc, questions):
    """
    Cover the printed "7)" / "26." at the head of each question.

    Canvas assigns its own numbering, so a number baked into the image would
    contradict it as soon as the bank is shuffled or only part of it is drawn
    into a quiz.

    Only the numeric prefix is covered, never the whole span: the number is not
    always its own text run (Q4's span is "4) Give the", so removing the span
    would delete words). The prefix width is measured with Helvetica, which is
    metrically compatible with the Arial the exam uses, and a white rectangle is
    painted over it. Painting rather than redacting means a slightly generous
    measurement can never delete a neighbouring glyph.

    Masking is keyed to the exact spans already identified as question starts,
    so numbered reagent lists ("1) LDA") inside a scheme are untouched.
    """
    starts = {(q["page"], q["y"]) for q in questions}
    masked = 0
    for pi, page in enumerate(doc):
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for sp in l["spans"]:
                    if (pi, round(sp["bbox"][1], 1)) not in starts:
                        continue
                    m = re.match(r"^(\s*\d{1,2}[).]\s*)", sp["text"])
                    if not m:
                        continue
                    prefix = m.group(1)
                    width = pymupdf.get_text_length(prefix, fontname="helv",
                                                    fontsize=sp["size"])
                    x0, y0, _, y1 = sp["bbox"]
                    rect = pymupdf.Rect(x0 - 1, y0 - 1, x0 + width - 0.6, y1 + 1)
                    page.draw_rect(rect, color=None, fill=(1, 1, 1))
                    masked += 1
    return masked


def content_rects(page):
    """Bounding boxes of every text line and image on a page."""
    rects = []
    for b in page.get_text("dict")["blocks"]:
        if b.get("type") == 0:
            for l in b.get("lines", []):
                rects.append(tuple(l["bbox"]))
    for im in page.get_image_info():
        rects.append(tuple(im["bbox"]))
    return rects


def snap_boundary(page, y, floor, eps=1.0):
    """
    Move a question boundary up so it never cuts through a graphic.

    An inline structure can be taller than the text line it sits on and so
    extend *above* the question number it belongs to -- Q27's target molecule
    spans y 250-295 while its own text line starts at 284. Cutting at the text
    line would slice that molecule in half, leaving it half in the previous
    question and half in this one.

    Whenever something straddles the cut, the cut moves above it; repeat until
    nothing straddles. `floor` keeps the boundary from climbing into the
    previous question's own content.
    """
    rects = content_rects(page)
    for _ in range(8):
        straddling = [r for r in rects if r[1] < y - eps < y + eps < r[3] and r[1] > floor]
        if not straddling:
            break
        y = min(r[1] for r in straddling) - 1.0
    return max(y, floor)


def boundaries(doc, questions, pad=2.0):
    """
    One cut line between each pair of consecutive questions, snapped above any
    graphic it would otherwise slice. The same value serves as the bottom of the
    question above and the top of the question below, so a structure rescued
    from one side of the cut cannot be lost on the other.
    """
    out = []
    for i, q in enumerate(questions):
        prev = questions[i - 1] if i else None
        floor = prev["y"] if prev and prev["page"] == q["page"] else 0.0
        out.append((q["page"], snap_boundary(doc[q["page"]], q["y"] - pad, floor)))
    return out


def crop(doc, start, end, path):
    """
    Render the page region between two boundaries. Questions that straddle a
    page break are rendered as two slices and stacked, so nothing is lost.
    """
    zoom = DPI / 72.0
    mat = pymupdf.Matrix(zoom, zoom)
    slices = []
    for pi in range(start[0], end[0] + 1):
        page = doc[pi]
        w, h = page.rect.width, page.rect.height
        top = start[1] if pi == start[0] else 0
        bottom = end[1] if pi == end[0] else h
        if bottom - top < 4:
            continue
        rect = pymupdf.Rect(0, max(top, 0), w, min(bottom, h))
        pix = page.get_pixmap(matrix=mat, clip=rect)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        # Trim each slice before stacking: a question that straddles a page
        # break would otherwise carry the empty bottom margin of the first page
        # and the empty top margin of the second into the middle of the image.
        img = trim(img, pad=10)
        if img is not None and img.height > 6:
            slices.append(img)

    width = max(s.width for s in slices)
    total = sum(s.height for s in slices)
    canvas = Image.new("RGB", (width, total), "white")
    y = 0
    for s in slices:
        canvas.paste(s, (0, y))
        y += s.height

    canvas.save(path)
    return canvas.size


def trim(img, pad=14, threshold=248):
    """
    Crop away the white margin so the question fills its image.

    Returns None for a slice containing no ink at all -- that happens when a
    question ends near a page break and the following page contributes only
    empty margin, which would otherwise be baked in as a tall white gap.
    """
    grey = img.convert("L")
    mask = grey.point(lambda v: 0 if v > threshold else 255)
    box = mask.getbbox()
    if not box:
        return None
    l, t, r, b = box
    l = max(l - pad, 0)
    t = max(t - pad, 0)
    r = min(r + pad, img.width)
    b = min(b + pad, img.height)
    return img.crop((l, t, r, b))


def main():
    os.makedirs(OUT, exist_ok=True)

    # answers from the key
    key = pymupdf.open(KEY_PDF)
    questions = resolve_answers(find_questions(collect_spans(key)),
                                collect_spans(key))

    # images from the blank, with leftover bold removed
    doc = pymupdf.open(BLANK_PDF)
    n_fixed = neutralize_bold(doc)
    print(f"neutralized {n_fixed} stray bold span(s) in the blank exam")
    n_masked = mask_question_numbers(doc, questions)
    print(f"masked {n_masked} printed question number(s)")

    # the two files must agree page-for-page or the crops would be misaligned
    blank_q = {q["n"]: (q["page"], q["y"]) for q in find_questions(collect_spans(doc))}
    for q in questions:
        if q["n"] <= LAST_Q and blank_q.get(q["n"]) != (q["page"], q["y"]):
            raise SystemExit(f"layout mismatch at Q{q['n']}: "
                             f"key={(q['page'], q['y'])} blank={blank_q.get(q['n'])}")

    bounds = boundaries(doc, questions)
    last = (doc.page_count - 1, doc[-1].rect.height)

    manifest = []
    for i, q in enumerate(questions):
        if q["n"] > LAST_Q:
            continue
        start = bounds[i]
        end = bounds[i + 1] if i + 1 < len(bounds) else last
        name = f"final_q{q['n']:02d}.png"
        size = crop(doc, start, end, os.path.join(OUT, name))
        manifest.append({
            "n": q["n"], "image": name, "size": size,
            "letters": q["letters"], "ans": q["ans"],
        })

    json.dump(manifest, open(MANIFEST, "w"), indent=1)

    unresolved = [m["n"] for m in manifest if len(m["ans"]) != 1]
    print(f"cropped {len(manifest)} questions -> {OUT}")
    print(f"answers resolved: {sum(1 for m in manifest if len(m['ans']) == 1)}/{len(manifest)}")
    if unresolved:
        print("UNRESOLVED:", unresolved)
    odd = [(m["n"], len(m["letters"])) for m in manifest if len(m["letters"]) not in (4, 5)]
    if odd:
        print("unusual choice counts:", odd)


if __name__ == "__main__":
    main()
