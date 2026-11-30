#!/usr/bin/env python3
"""
Validate the learning-type tags and variants for the adaptive Question Bank.

    python3 validate_learning_types.py

Checks (exit status 1 and a list of problems when any fails):
  * the Elixir registry (learning_types.ex) and learning_types.py agree on the ten ids
  * question_map.json: all 199 Canvas questions have a valid primary_learning_type,
    1-2 valid distinct learning_types starting with the primary one, source "canvas",
    and still carry unit, concept and kind
  * every (unit 1..7, learning type) pair has at least one variant (70 cells),
    at least 100 variants in total
  * variants: unique ids that follow qb:lt:u<unit>:<concept>:<type>:<slug>, concept is a
    real concept of that unit, four distinct choices a-d with content, a correct_choice
    in a-d, non-empty stem/hints/feedback, 1-2 hints, valid Slate nodes and LaTeX
  * every variant is also in question_map.json with matching tags
"""

import json
import os
import re
import sys

from learning_types import KINDS, DIFFICULTIES, LEARNING_TYPES, UNITS

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, "..", "oli-torus", "priv", "question_bank")
EX = os.path.join(HERE, "..", "oli-torus", "lib", "oli", "question_bank", "learning_types.ex")

KNOWN_MACROS = {
    "ce", "pi", "sigma", "alpha", "beta", "gamma", "delta", "psi", "phi", "Delta", "times",
    "to", "rightarrow", "approx", "circ", "text", "log", "pm", "ll", "H", "n",
}

problems = []


def bad(msg):
    problems.append(msg)


def load(name):
    with open(os.path.join(BANK, name), encoding="utf-8") as f:
        return json.load(f)


def check_registry():
    with open(EX, encoding="utf-8") as f:
        src = f.read()
    ex_ids = re.findall(r'^\s+id: "([a-z_]+)",$', src, re.M)
    if ex_ids != LEARNING_TYPES:
        bad(f"learning_types.ex ids {ex_ids} do not match learning_types.py {LEARNING_TYPES}")


def check_types(q, where):
    primary = q.get("primary_learning_type")
    types = q.get("learning_types")
    if primary not in LEARNING_TYPES:
        bad(f"{where}: bad primary_learning_type {primary!r}")
    if not isinstance(types, list) or not 1 <= len(types) <= 2:
        bad(f"{where}: learning_types must have 1-2 entries, got {types!r}")
        return
    if any(t not in LEARNING_TYPES for t in types) or len(set(types)) != len(types):
        bad(f"{where}: invalid or repeated learning_types {types!r}")
    if types[0] != primary:
        bad(f"{where}: learning_types[0] {types[0]!r} is not the primary {primary!r}")


def walk(nodes, where, formulas):
    """Validate Slate nodes; collect inline formula sources."""
    if not isinstance(nodes, list) or not nodes:
        bad(f"{where}: empty or non-list content")
        return ""
    text = []
    for n in nodes:
        if "text" in n:
            text.append(n["text"])
            if "\\" in n["text"]:
                bad(f"{where}: stray backslash in text {n['text']!r}")
            continue
        if not n.get("type") or not n.get("id"):
            bad(f"{where}: element without type or id: {n!r}")
        if n.get("type") == "formula_inline":
            src = n.get("src", "")
            formulas.append(src)
            if n.get("subtype") != "latex" or not src.strip():
                bad(f"{where}: bad formula node {n!r}")
            text.append(src)
        text.append(walk(n.get("children", []), where, formulas))
    return " ".join(text)


def check_formula(src, where):
    if src.count("{") != src.count("}"):
        bad(f"{where}: unbalanced braces in {src!r}")
    if "\\(" in src or "\\)" in src or "$" in src:
        bad(f"{where}: delimiters inside formula {src!r}")
    for macro in re.findall(r"\\([A-Za-z]+)", src):
        if macro not in KNOWN_MACROS:
            bad(f"{where}: unexpected LaTeX macro \\{macro} in {src!r}")
    if src.count("\\ce{") and not src.rstrip().endswith("}") and src.strip().startswith("\\ce{"):
        pass


def check_canvas(qmap):
    canvas = {k: v for k, v in qmap["questions"].items() if v.get("source") == "canvas"}
    if len(canvas) != 199:
        bad(f"expected 199 canvas questions, found {len(canvas)}")
    for key, q in canvas.items():
        check_types(q, key)
        if not (isinstance(q.get("unit"), int) and q["unit"] in UNITS):
            bad(f"{key}: bad unit")
        if not q.get("concept") or q.get("kind") not in KINDS:
            bad(f"{key}: missing concept or bad kind")
    return canvas


def check_variants(variants, qmap, canvas):
    qs = variants["questions"]
    if len(qs) < 100:
        bad(f"only {len(qs)} variants (need at least 100)")

    unit_concepts = {}
    for q in canvas.values():
        unit_concepts.setdefault(q["unit"], set()).add(q["concept"])

    seen, cells = set(), {}
    id_re = re.compile(r"^qb:lt:u([1-7]):(bank_[a-z0-9_]+):([a-z_]+):([a-z0-9-]+)$")
    for q in qs:
        qid = q.get("id", "?")
        if qid in seen:
            bad(f"duplicate id {qid}")
        seen.add(qid)
        m = id_re.match(qid)
        if not m:
            bad(f"{qid}: id does not match qb:lt:u<unit>:<concept>:<type>:<slug>")
            continue
        unit, concept, ltype = int(m.group(1)), m.group(2), m.group(3)
        if q["unit"] != unit or q["concept"] != concept or q["primary_learning_type"] != ltype:
            bad(f"{qid}: id disagrees with unit/concept/primary_learning_type")
        if concept not in unit_concepts.get(unit, ()):
            bad(f"{qid}: {concept} is not a unit {unit} concept")
        if q.get("kind") not in KINDS:
            bad(f"{qid}: bad kind {q.get('kind')!r}")
        if q.get("difficulty") not in DIFFICULTIES:
            bad(f"{qid}: bad difficulty {q.get('difficulty')!r}")
        if q.get("source") != "learning_type_variant":
            bad(f"{qid}: source must be learning_type_variant")
        check_types(q, qid)
        cells[(unit, ltype)] = cells.get((unit, ltype), 0) + 1

        formulas = []
        if not walk(q.get("stem"), f"{qid} stem", formulas).strip():
            bad(f"{qid}: empty stem")
        if not walk(q.get("feedback"), f"{qid} feedback", formulas).strip():
            bad(f"{qid}: empty feedback")

        choices = q.get("choices") or []
        if [c.get("id") for c in choices] != ["a", "b", "c", "d"]:
            bad(f"{qid}: choices must have ids a, b, c, d")
        texts = []
        for c in choices:
            texts.append(walk(c.get("content"), f"{qid} choice {c.get('id')}", formulas).strip())
        if len(set(texts)) != 4 or "" in texts:
            bad(f"{qid}: choices are not four distinct non-empty answers")
        if q.get("correct_choice") not in ("a", "b", "c", "d"):
            bad(f"{qid}: bad correct_choice {q.get('correct_choice')!r}")

        hints = q.get("hints")
        if not isinstance(hints, list) or not 1 <= len(hints) <= 2 or any(
            not isinstance(h, str) or not h.strip() for h in hints
        ):
            bad(f"{qid}: needs 1-2 non-empty hint strings")
        else:
            for h in hints:
                if "\\" in h or re.search(r"\b(?:choice|option|answer) [a-d]\b", h, re.I):
                    bad(f"{qid}: hint has LaTeX or names a choice letter: {h!r}")

        for src in formulas:
            check_formula(src, qid)

        mapped = qmap["questions"].get(qid)
        if not mapped:
            bad(f"{qid}: missing from question_map.json")
        elif (mapped["unit"], mapped["concept"], mapped["kind"], mapped["primary_learning_type"],
              mapped["learning_types"], mapped["source"]) != (
                q["unit"], q["concept"], q["kind"], q["primary_learning_type"],
                q["learning_types"], q["source"]):
            bad(f"{qid}: question_map.json entry does not match the variant")

    for unit in UNITS:
        for t in LEARNING_TYPES:
            if cells.get((unit, t), 0) < 1:
                bad(f"no variant for unit {unit} x {t}")

    extra = {k for k, v in qmap["questions"].items() if v.get("source") == "learning_type_variant"} - seen
    if extra:
        bad(f"question_map.json has variants not in learning_type_variants.json: {sorted(extra)[:3]}")
    return cells


def report(canvas, cells, variants):
    print(f"Canvas questions tagged: {len(canvas)}")
    print(f"Variants: {len(variants['questions'])}; cells covered: "
          f"{sum(1 for v in cells.values() if v)} of {len(UNITS) * len(LEARNING_TYPES)}")
    short = {t: t[:6] for t in LEARNING_TYPES}
    print("\nunit  " + " ".join(f"{short[t]:>6}" for t in LEARNING_TYPES) + "   total   (canvas primary / variants)")
    for unit in UNITS:
        cv = {t: sum(1 for q in canvas.values() if q["unit"] == unit and q["primary_learning_type"] == t)
              for t in LEARNING_TYPES}
        row = " ".join(f"{cv[t]:>3}/{cells.get((unit, t), 0):<2}" for t in LEARNING_TYPES)
        print(f"  {unit}   {row}   {sum(cv.values()):>3}/{sum(cells.get((unit, t), 0) for t in LEARNING_TYPES)}")
    tot_c = {t: sum(1 for q in canvas.values() if q["primary_learning_type"] == t) for t in LEARNING_TYPES}
    tot_v = {t: sum(cells.get((u, t), 0) for u in UNITS) for t in LEARNING_TYPES}
    print(" all  " + " ".join(f"{tot_c[t]:>3}/{tot_v[t]:<2}" for t in LEARNING_TYPES)
          + f"   {sum(tot_c.values())}/{sum(tot_v.values())}")
    pos = {}
    for q in variants["questions"]:
        pos[q["correct_choice"]] = pos.get(q["correct_choice"], 0) + 1
    print(f"\ncorrect-answer positions: {dict(sorted(pos.items()))}")


def main():
    qmap = load("question_map.json")
    variants = load("learning_type_variants.json")
    check_registry()
    canvas = check_canvas(qmap)
    cells = check_variants(variants, qmap, canvas)
    report(canvas, cells, variants)
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for p in problems[:80]:
            print("  -", p)
        sys.exit(1)
    print("\nOK: all learning-type checks passed")


if __name__ == "__main__":
    main()
