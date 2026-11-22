#!/usr/bin/env python3
"""
Final_Exam_Question_Bank -- questions 1-50 of the CHEM 8C SU-24 final.

Each item shows the question exactly as it appeared on the exam (cropped from
the blank paper, so the key's bold answer is not visible) and offers the
lettered choices a-e. Run the extractor first:

    python3 extract_final_exam.py
    python3 build_final_exam.py

Answers are taken from the instructor key, where the correct choice is bolded;
extract_final_exam.py recovers that from the PDF font rather than by eye.

These items carry NO feedback and NO provenance. Because the questions are
reused from a past exam, anything student-visible that names the source -- the
feedback prose, the image alt text, or the `<!-- source: -->` comment qtipack
normally embeds in the stem -- is deliberately omitted. The instructor-facing
question titles still number the items, and the review sheet still lists the key.
"""

import json
import os

from qtipack import build_all, img

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "Final_Exam_Question_Bank")
FIG_DIR = os.path.join(HERE, "final_exam_figures")
MANIFEST = os.path.join(HERE, "final_exam_manifest.json")

LETTER_TEXT = {
    "a": "a", "b": "b", "c": "c", "d": "d", "e": "e",
}


def build_questions():
    manifest = json.load(open(MANIFEST))
    out = []
    for m in manifest:
        n = m["n"]
        letters = m["letters"] or ["a", "b", "c", "d", "e"]
        # Q6 mislabels its fourth option "b)" on the original exam, so the
        # detected set is {a,b,c,e}; offer the full a-e range there instead.
        if len(letters) < 4:
            letters = ["a", "b", "c", "d", "e"]
        ans = m["ans"][0]
        if ans not in letters:
            letters = sorted(set(letters) | {ans})

        out.append({
            "title": f"Final Exam Q{n:02d}",
            "source": "",           # no <!-- source --> comment in the stem
            # No question number in the stem: Canvas assigns its own numbering,
            # and a hard-coded one would contradict it whenever the bank is
            # shuffled or only a subset is drawn into a quiz.
            "stem": "<p>Select the correct lettered choice.</p>",
            "scheme": [img(os.path.join(FIG_DIR, m["image"]))],
            "scheme_alt": ("The reaction or structures under consideration, shown with the "
                           "lettered answer choices."),
            "choices": [LETTER_TEXT[c] for c in letters],
            "correct": letters.index(ans),
            "feedback": "",         # no student-visible feedback
        })
    return out


BANKS = [
    {
        "id": "bank_final_exam",
        "zip_name": "Final_Exam_Question_Bank.zip",
        "title": "Final_Exam_Question_Bank",
        "description": "Questions 1-50 of the CHEM 8C Summer 2024 final exam, reproduced "
                       "as images with lettered multiple-choice answers.",
        "questions": build_questions(),
    },
]


if __name__ == "__main__":
    if not os.path.isdir(FIG_DIR):
        raise SystemExit("run extract_final_exam.py first")
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_Final_Exam.md",
              preview_name="PREVIEW_Final_Exam.html",
              heading="CHEM 8C — Final Exam Question Bank (Q1-50)")
