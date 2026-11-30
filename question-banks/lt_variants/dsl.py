r"""
Authoring helper for the learning-type variants.

    Q = maker(1)
    Q("bank_nas_mechanism", "arrow_mechanism", "first-arrow", stem=..., answer=...,
      wrong=[..., ..., ...], hints=[...], feedback=...)

Text is plain text plus inline LaTeX written as \(...\) (mhchem's \ce{...} is
available); blank lines split paragraphs. build_learning_type_variants.py
turns this into Torus Slate nodes, and places the correct answer at a
deterministic, balanced position, so authors never write a choice letter.
"""

DEFAULT_KIND = {
    "arrow_mechanism": "mechanism",
    "synthesis_strategist": "synthesis",
    "exam_application": "exam",
}


def maker(unit):
    def q(concept, lt, slug, stem, answer, wrong, hints, feedback, second=None,
          kind=None, diff="core"):
        assert len(wrong) == 3, (unit, concept, lt, slug)
        return {
            "unit": unit, "concept": concept, "lt": lt, "slug": slug,
            "kind": kind or DEFAULT_KIND.get(lt, "concept"),
            "second": second, "diff": diff,
            "stem": stem.strip(), "answer": answer.strip(),
            "wrong": [w.strip() for w in wrong],
            "hints": [h.strip() for h in hints],
            "feedback": feedback.strip(),
        }
    return q
