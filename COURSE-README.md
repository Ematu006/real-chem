# CHEM 8C on Torus

The build for **CHEM 8C: Organic Chemistry III** (UC Riverside) on
[OLI Torus](https://github.com/Simon-Initiative/oli-torus), Carnegie Mellon's open-source courseware
platform. The course runs at **https://torus.cloudcore-ai.cc**.

> **Private:** the question banks include homework and exam questions with their answer keys.

## What's here

| Folder | What it does |
|---|---|
| [`question-banks/`](question-banks/README.md) | Python builders for the course's questions. Each `build_*.py` holds the question data and writes a Canvas QTI quiz bank plus the same questions as Torus activities, with structures drawn by RDKit. `torus_push.py` sends them to the server and lays out the course on the REAL Chem model (`torus_course.json`, `torus_placement.json`, `torus_layout.exs`). |
| [`textbook/`](textbook/README.md) | Converts the OpenStax *Organic Chemistry* textbook (CC BY-NC-SA 4.0) from its CNXML source into a Torus project: chapters, sections, figures and the book's interactive problems. |
| [`server/`](server/README.md) | How Torus itself is deployed with Docker Compose. `server/mojave/` is the public copy behind a Cloudflare Tunnel; the rest is a private test copy on another machine. |

## How the course is put together

```
OpenStax CNXML ── textbook/build_course.py ──> Torus project (482 pages, the book's own problems)
question data  ── question-banks/build_*.py ──> practice    -> "Did I Get This?" on section pages
                                                 homework    -> a graded Module Checkpoint per chapter
                                                 exams       -> question pools drawn by Unit Checkpoints
                   question-banks/torus_push.py ─> the server, then torus_layout.exs arranges
                                                   Units 1-7 with intro pages and checkpoints
```

## Building questions locally

Python 3.10 or newer with RDKit and Pillow:

```bash
python3 -m venv ~/.venvs/question_banks
~/.venvs/question_banks/bin/pip install rdkit pillow
cd question-banks
~/.venvs/question_banks/bin/python build_ch24_hw.py     # writes U26_Ch24_HW/ and a QTI zip
```

The output (bank folders, zips, `PREVIEW_*.html` pages to check the questions in a browser) is not
tracked; see `.gitignore`. Pushing to the live course needs SSH access to the server, so for now
that step is Josh's.

## Making changes

The working copies live in Josh's files, and this repo is refreshed from them with
`export-chem8c-repo.sh`. To change something, open a pull request or an issue here; Josh merges
it back. Edits pushed straight to `main` would be overwritten by the next refresh.
