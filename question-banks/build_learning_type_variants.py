#!/usr/bin/env python3
r"""
Build the learning-type variant questions for the adaptive Question Bank.

Source: question-banks/lt_variants/unit1.py ... unit7.py (authored chemistry,
one module per unit; see lt_variants/dsl.py for the format).
Output: ../oli-torus/priv/question_bank/learning_type_variants.json

    python3 build_learning_type_variants.py
    python3 torus_question_map.py      # then merge them into question_map.json

Text is plain text plus inline LaTeX written \(...\) (mhchem \ce{...} works in
Torus); it is compiled to Torus Slate nodes (paragraphs with formula_inline
nodes). Hints are plain strings, so their LaTeX is flattened to Unicode. The
correct answer is placed at a deterministic, balanced position. The output is
reproducible: no timestamps, sorted ids, fixed seed.
"""

import hashlib
import json
import os
import random
import re
import sys

from learning_types import CODES, DIFFICULTIES, KINDS, LEARNING_TYPES
from lt_variants import unit1, unit2, unit3, unit4, unit5, unit6, unit7

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "oli-torus", "priv", "question_bank", "learning_type_variants.json")

MODULES = [unit1, unit2, unit3, unit4, unit5, unit6, unit7]
LETTERS = ["a", "b", "c", "d"]
FORMULA = re.compile(r"\\\((.*?)\\\)", re.S)

# LaTeX -> Unicode for the plain-text hints.
SYMBOLS = {
    r"\pi": "π", r"\sigma": "σ", r"\alpha": "α", r"\beta": "β", r"\gamma": "γ",
    r"\delta": "δ", r"\psi": "ψ", r"\phi": "φ", r"\Delta": "Δ", r"\times": "×",
    r"\rightarrow": "→", r"\to": "→", r"\approx": "≈", r"\circ": "°",
    r"\log": "log", r"\ll": "≪", r"\pm": "±",
}


def flatten_latex(src):
    """Readable plain text for a LaTeX fragment."""
    s = src
    s = re.sub(r"\\ce\{([^{}]*)\}", lambda m: m.group(1), s)
    s = re.sub(r"\\text\{([^{}]*)\}", lambda m: m.group(1), s)
    s = re.sub(r"\^\{([^{}]*)\}", lambda m: m.group(1).replace("-", "\u2212"), s)
    s = re.sub(r"\^([+\-])", lambda m: m.group(1).replace("-", "\u2212"), s)
    s = re.sub(r"\^\*", "*", s)
    s = re.sub(r"_\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"_([A-Za-z0-9])", r"\1", s)
    for k in sorted(SYMBOLS, key=len, reverse=True):
        s = s.replace(k, SYMBOLS[k])
    s = s.replace("\\,", " ").replace("\\;", " ").replace("\\ ", " ")
    s = s.replace("{", "").replace("}", "")
    if "\\" in s:
        raise SystemExit(f"cannot flatten LaTeX: {src!r} -> {s!r}")
    return s


def plain(text):
    return " ".join(FORMULA.sub(lambda m: flatten_latex(m.group(1)), text).split())


class Ids:
    def __init__(self, key):
        self.tag = hashlib.sha1(key.encode()).hexdigest()[:6]
        self.n = 0

    def __call__(self):
        self.n += 1
        return f"lt{self.tag}{self.n:03d}"


def paragraph(line, ids):
    children, pos = [], 0

    def text(t):
        if t:
            children.append({"text": t})

    def formula(src):
        if not children or "text" not in children[-1]:
            children.append({"text": ""})
        children.append({"type": "formula_inline", "id": ids(), "subtype": "latex",
                         "src": src.strip(), "children": [{"text": ""}]})

    for m in FORMULA.finditer(line):
        text(line[pos:m.start()])
        formula(m.group(1))
        pos = m.end()
    text(line[pos:])
    if not children:
        children.append({"text": ""})
    if "text" not in children[-1]:
        children.append({"text": ""})
    return {"type": "p", "id": ids(), "children": children}


def slate(text, ids):
    lines = [ln.strip() for ln in text.split("\n") if ln.strip()]
    return [paragraph(ln, ids) for ln in lines]


def build():
    entries = []
    for mod in MODULES:
        entries.extend(mod.QUESTIONS)

    seen, out = set(), []
    for e in entries:
        lt = e["lt"]
        if lt not in LEARNING_TYPES:
            raise SystemExit(f"unknown learning type {lt}")
        qid = f"qb:lt:u{e['unit']}:{e['concept']}:{lt}:{e['slug']}"
        if qid in seen:
            raise SystemExit(f"duplicate id {qid}")
        seen.add(qid)
        types = [lt] + ([e["second"]] if e["second"] else [])
        assert all(t in LEARNING_TYPES for t in types) and len(set(types)) == len(types), qid
        assert e["kind"] in KINDS and e["diff"] in DIFFICULTIES, qid
        out.append((qid, e, types))
    out.sort(key=lambda t: t[0])

    # Balanced, deterministic position for the correct answer.
    rng = random.Random(20261130)
    pool = [i % 4 for i in range(len(out))]
    rng.shuffle(pool)

    questions = []
    for (qid, e, types), pos in zip(out, pool):
        ids = Ids(qid)
        texts = list(e["wrong"])
        texts.insert(pos, e["answer"])
        choices = [{"id": LETTERS[i], "content": slate(t, ids)} for i, t in enumerate(texts)]
        questions.append({
            "id": qid,
            "unit": e["unit"],
            "concept": e["concept"],
            "kind": e["kind"],
            "primary_learning_type": types[0],
            "learning_types": types,
            "difficulty": e["diff"],
            "source": "learning_type_variant",
            "stem": slate(e["stem"], ids),
            "choices": choices,
            "correct_choice": LETTERS[pos],
            "hints": [plain(h) for h in e["hints"]],
            "feedback": slate(e["feedback"], ids),
        })
    return {
        "_about": "Generated by question-banks/build_learning_type_variants.py from "
                  "question-banks/lt_variants/. Do not edit by hand.",
        "learning_types": LEARNING_TYPES,
        "questions": questions,
    }


if __name__ == "__main__":
    data = build()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    qs = data["questions"]
    print(f"{len(qs)} variants written to {os.path.relpath(OUT, HERE)}")
    per = {}
    for q in qs:
        per[(q["unit"], q["primary_learning_type"])] = per.get((q["unit"], q["primary_learning_type"]), 0) + 1
    print(f"(unit, type) cells covered: {len(per)} of {7 * len(LEARNING_TYPES)}")
