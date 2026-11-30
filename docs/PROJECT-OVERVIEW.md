# Real Chem: project overview

This is the one-stop explanation of the repo: what it is, what every folder
does, how a question gets from a Python file to a student's screen, what we
added on top of OLI Torus, and how to run it.

> **Private repo.** `question-banks/` holds homework and exam questions with
> their answer keys. Do not make it public, and never commit `.env` files.

## 1. What this is

**CHEM 8C: Organic Chemistry III** (UC Riverside) runs on
[OLI Torus](https://github.com/Simon-Initiative/oli-torus), Carnegie Mellon's
open-source courseware platform (Elixir/Phoenix + React). This repo combines
three things so the whole course can be built and run from one clone:

1. **The Torus platform** (`oli-torus/`), upstream **v0.34.3**, plus the
   student-facing features we added (section 4).
2. **The course content pipeline** (`textbook/`, `question-banks/`), Josh
   Hartman's code that turns the OpenStax textbook and our question data into a
   Torus course.
3. **Deployment** (`server/`), Docker Compose files for Linux servers and for a
   Windows PC (EvanPC).

The live course is at https://torus.cloudcore-ai.cc (Josh's server). The
Windows stack is a separate, tailnet-only copy.

## 2. Repo map

| Path | What it is |
|---|---|
| `oli-torus/` | The Torus platform. Upstream code, with our additions listed in section 4. |
| `textbook/` | OpenStax *Organic Chemistry* (CNXML) to a Torus project: chapters, sections, figures, the book's interactive problems. |
| `question-banks/` | Python builders for practice, homework and exam questions; learning-type tagging and variants; the script that pushes it all to a server. |
| `server/` | Docker Compose deployment (Linux, Josh's mojave copy, Windows). |
| `docs/` | Design docs. Currently [`question-bank-algorithm.md`](question-bank-algorithm.md). |
| `COURSE-README.md` | Josh's original README for the course build. |
| `README.md` | Short summary of how the repo was combined, remotes, known gaps. |
| `assets/icon.svg` | Repo icon. |

Origin: `oli-torus/` is unmodified upstream at the start (commit `a301b29`);
`textbook/`, `question-banks/` and `server/` come from
`joshthechemist/chem8c-torus` @ `f5516b8`. Everything after that is ours.

## 3. How the course is built (the content pipeline)

```
OpenStax CNXML ──textbook/build_course.py──────────> Torus project (482 pages,
                                                      the book's own problems)

question data ──question-banks/build_*.py──────────> per-bank folders:
                                                      QTI zip (for Canvas)
                                                      torus/bank.json + images
                                                      PREVIEW_*.html

bank.json files ──question-banks/torus_push.py─────> the server, then:
                   torus_qb_sync.exs   creates/updates each question as a Torus activity
                   torus_layout.exs    arranges Units 1-7 from torus_course.json
```

### 3.1 Textbook (`textbook/`)

- `build_course.py` converts the OpenStax CNXML source into a Torus project.
  `fetch_exercises.py` pulls the book's exercises; `units.json` maps chapters
  to the course's units; `check_render.exs` and `fix_link_punctuation.exs` are
  Elixir helpers run against the project for rendering checks and link cleanup.
- Seven course units cover chapters 20-30; the rest of the book sits in the
  appendices.

### 3.2 Question banks (`question-banks/`)

| File(s) | Role |
|---|---|
| `build_chNN.py` | **Practice** questions for chapter NN. They become "Did I Get This?" questions at the end of textbook sections. |
| `build_chNN_hw.py` | **Homework** for chapter NN. Becomes a graded Module Checkpoint. |
| `build_exam1.py`, `build_exam2.py`, `build_final_exam.py` | **Exam** questions, stored in the Activity Bank and drawn into graded Unit Checkpoints. `extract_final_exam.py`, `make_exam2_figures.py` and `final_exam_figures/` support them. |
| `chemdraw.py` | Draws molecule structures with RDKit (and Pillow, using `fonts/`). |
| `build_qti.py`, `qtipack.py` | Write a Canvas QTI quiz bank. |
| `toruspack.py` | Writes the Torus form: `torus/bank.json` plus images. Computes a content hash per question so re-pushes only change what changed. |
| `torus_push.py` | Copies bank folders to the server, syncs images into the media bucket, then runs the two Elixir scripts inside the live node. Safe to re-run. `--local` targets a local Docker stack; `--publish "<label>"` publishes. |
| `torus_qb_sync.exs` | Creates or updates each question as an activity. Stable id: `qb:<bank id>:<question slug>`. Removed questions are marked deleted, not erased. |
| `torus_layout.exs` | Lays out the course from `torus_course.json` / `torus_placement.json`: units, intro pages, checkpoints, "Did I Get This?" placement. |
| `torus_course.json` | The course layout: title, intro text, the 7 units (titles, chapters, intros, problem lists). Edit and re-run to change the course. |
| `torus_placement.json` | Which question goes where, with a one-line "why" for each. |

The course shape:

| Unit | Title | Chapters |
|---|---|---|
| 1 | Carboxylic Acids and Derivatives | 20, 21 |
| 2 | Alpha Carbon Chemistry | 22, 23 |
| 3 | Amines | 24 |
| 4 | Amino Acids | 26 |
| 5 | Carbohydrates | 25 |
| 6 | Lipids and Nucleic Acids | 27, 28 |
| 7 | Pericyclic Reactions | 30 |

Each textbook chapter is a **module** ending in a graded Module Checkpoint
(3 attempts, best score counts). Each unit ends in a graded Unit Checkpoint
that draws from the exam pool.

### 3.3 Learning types and variants (`question-banks/`)

Every Question Bank question is tagged with one primary (and optionally one
secondary) **learning type**. There are ten, shared by Python and Elixir:

`visual_spatial`, `arrow_mechanism`, `worked_example`, `analogy_intuition`,
`error_spotter`, `scaffolded_steps`, `pattern_recognition`,
`synthesis_strategist`, `rule_theory`, `exam_application`.

| File | Role |
|---|---|
| `learning_types.py` | The ten ids (Python side). The Elixir twin is `oli-torus/lib/oli/question_bank/learning_types.ex`. |
| `learning_type_tags.py` | Hand-assigned tags for the 199 Canvas questions. |
| `lt_variants/` (`dsl.py`, `unit1.py` ... `unit7.py`) | Authoring of **140 extra variant questions** written to teach the same concepts through a different learning type. Plain text + inline LaTeX; the builder places the correct answer at a balanced position. |
| `build_learning_type_variants.py` | Builds `oli-torus/priv/question_bank/learning_type_variants.json` from `lt_variants/`. Generated, do not edit by hand. |
| `torus_question_map.py` | Builds `oli-torus/priv/question_bank/question_map.json` (339 questions: 199 Canvas + 140 variants, each with unit, concept, kind and learning types) from `torus_placement.json` and `torus_course.json`. Refuses to run if a tag is missing. |
| `validate_learning_types.py` | Checks that the Python and Elixir type ids agree. |

## 4. What we added to Torus

Everything below lives in `oli-torus/` and is **ours, not upstream**. The
upstream files we touched are small (router, nav layouts, Learn page,
`graded.ex`, `config/runtime.exs`).

### 4.1 Adaptive Question Bank (`lib/oli/question_bank*`)

A personal route through each unit. Full design in
[`question-bank-algorithm.md`](question-bank-algorithm.md); the short version:

- **Student flow:** a 10-question **diagnostic**, then **practice sets** of 5
  chosen from the student's profile (weak concepts first, plus spaced-review
  re-checks), then a 10-question **unit re-check**. The change from diagnostic
  to re-check is the unit's *gain*. Answers are ungraded practice; they update
  the profile and never touch Torus attempts or the gradebook.
- **The profile** (one row per student per section, table
  `question_bank_profiles`) holds concept mastery (Beta estimates with recency
  weighting), learning style, strategy settings and per-unit history.
- **Three jobs:** `Style` finds how the student learns; `Selector` picks the
  questions; `Strategy` treats each course setting as a small bandit and
  credits it with the unit's gain, so the settings improve per student.
- **Learning-type profile** (`LearningProfile`, `Classifier`): which of the ten
  learning types fits the student best, built from Question Bank answers, DOT
  chat signals and graded Torus work. A deterministic heuristic always works;
  Claude can refine it. Students can see it and override it
  (`learning_profile_card.ex`, "Customize learning style" / "Reset to AI
  auto-detect").
- **Live mid-set rebalancing:** the selector adapts the rest of a set after
  each answer and shows a "tailoring" badge explaining why.
- **Course sync** (`CourseSync`): folds graded lessons and unit checkpoints
  into the same profile. It is triggered from
  `Oli.Delivery.Attempts.PageLifecycle.Graded.finalize/1` in a separate process,
  so it can never slow or fail grading, and it is idempotent.
- **Advisor:** `Advisor.Heuristic` (default; templates, no network) or
  `Advisor.Claude` (a registered Torus GenAI model; given only numbers and the
  course's own explanation, falls back to the heuristic on any error).
- **UI:** `QuestionBankLive` (`/sections/:slug/question_bank?unit=n`) and
  `UnitPracticeComponent`, which runs the same flow inline in Step 2 of the
  Learn page.

### 4.2 DOT, the AI tutor chat (`lib/oli/dot*`)

A chat page at `/sections/:slug/dot` with saved conversation threads
(`dot_conversations` table, `DotLive`, a `dot_chat.ts` JS hook).

- **Responder** is pluggable. `Responder.Scripted` is the default (fixed
  rules, no API, no key). `Responder.Claude` calls a live model and falls back
  to scripted when there is no key or the call fails.
- **Grounded in the real course:** `CourseLinks` finds actual CHEM 8C pages and
  units; `QuestionSearch` finds real Question Bank problems. Links are
  relative and stay inside the section.
- **Profile loop:** `ProfileUpdater` reads each message for the concepts it is
  about, struggle or mastery cues, and how the student asks to be taught
  ("draw it", "step by step"), and folds those signals into the learning
  profile. The message text itself is never stored, and Claude only sees counts
  and cue types.
- **Profile source:** `Profiles.QuestionBank` (real adaptive history) when the
  Question Bank is on, otherwise `Profiles.Stub` (a fixture).
- Markdown replies are sanitized (`Dot.Markdown`).

### 4.3 Student workspace and Learn page redesign

- **Workspace** (`student_workspace.ex`, `workspace_data.ex`): redesigned Home,
  Schedule and Assignments with an Overdue / Due Soon / Upcoming / Completed
  tracker and unit progress cards; grouped sidebar in `layouts.ex`.
- **Learn page, Units view** (`learn_live.ex`, `learn_unit_data.ex`,
  `learn_units.ex`): one banner for the seven units and, for the selected unit,
  a guided breakdown: Introduction, **Mini Practice Diagnostic** (the Question
  Bank), Chapters & Modules, Unit Checkpoint. Appendices stay collapsed
  below. The Units view is the default; the original gallery view is still
  available from the view selector, and the Units view is preserved when going
  back from a lesson.
- Everything uses existing Torus Tailwind tokens, so light and dark mode follow
  the theme.

### 4.4 Changes to upstream files (so you can re-apply on an upgrade)

| File | Change |
|---|---|
| `lib/oli_web/router.ex` | Routes `/dot` and `/question_bank` (and their preview variants). |
| `lib/oli/delivery/attempts/page_lifecycle/graded.ex` | After finalizing, `CourseSync.sync_later/2`. |
| `config/runtime.exs` | `DOT_RESPONDER`, `QUESTION_BANK_ENABLED`, `QUESTION_BANK_MODEL_ID`. |
| `config/test.exs` | DOT uses the stub profile; Learn defaults to the gallery view so upstream tests still pass. |
| Learn / Index / Schedule / Assignments / Lesson live views, `layouts.ex`, `icons.ex`, `view_selector.ex` | Workspace and Learn redesign. |
| `priv/repo/migrations/` | `create_dot_conversations`, `create_question_bank_profiles`. |

## 5. Configuration

| Variable | Default | Effect |
|---|---|---|
| `QUESTION_BANK_ENABLED` | `false` | Turns on the Question Bank, its nav and Learn content, profile building and course sync. DOT also reads real profiles when this is on. |
| `QUESTION_BANK_MODEL_ID` | unset | Id of a GenAI model registered in Torus admin. Enables the Claude advisor and classifier. The API key stays with the registered model. Malformed values mean "no model". |
| `DOT_RESPONDER` | `scripted` | `claude` selects the Claude responder. |
| `ANTHROPIC_API_KEY` | unset | Read from the environment at call time by the Claude responder. Without it DOT stays scripted. |
| `DOT_MODEL` | `claude-sonnet-5-5` | Model for the Claude responder. |
| `:learn_default_view` (app config) | `:units` | Learn default view; `config/test.exs` sets `:gallery`. |

Nothing in the adaptive loop needs AI. With no keys set the whole system still
works using heuristics and scripted replies.

## 6. Running and deploying

### 6.1 Build the questions locally

Python 3.10+ with RDKit and Pillow:

```bash
python3 -m venv ~/.venvs/question_banks
~/.venvs/question_banks/bin/pip install rdkit pillow
cd question-banks
~/.venvs/question_banks/bin/python build_ch24_hw.py   # writes U26_Ch24_HW/ and a QTI zip
```

Output folders, zips and `PREVIEW_*.html` are gitignored; open the preview page
to check questions in a browser.

### 6.2 Linux server (`server/`)

- `make-env.sh` generates secrets (run first, as the app user); `install-root.sh`
  installs them and does the one-time host setup (root); `redeploy.sh [ref]` clones Torus, checks out the ref in
  `TORUS_REF` (currently `v0.34.3`) and builds and restarts the stack.
- `docker-compose.yml`: Postgres (pgvector), RustFS (S3-compatible media
  store), and the Torus app. Everything binds to `127.0.0.1`; the only way in
  is `tailscale serve`, or on mojave a Cloudflare Tunnel.
- `Dockerfile.v0.34` is upstream's Dockerfile moved to Debian 12 because the
  stock one no longer builds. The compose file builds from `../oli-torus`.
- `server/mojave/` is the public copy (Caddy, Cloudflare Tunnel, account
  scripts, import/clone helpers). Its scripts still assume Josh's
  `~/mirror/apps/Torus/deploy/` paths.

### 6.3 Windows (`server/windows/`, EvanPC)

Same stack on Docker Desktop, reachable only over Tailscale. Two commands:

```powershell
powershell -ExecutionPolicy Bypass -File server\windows\start.ps1       # build, boot, tailscale serve
powershell -ExecutionPolicy Bypass -File server\windows\seed-local.ps1  # textbook, banks, publish, accounts
```

`install-prereqs.ps1` (elevated, once) installs WSL 2 and Docker Desktop.
Secrets are generated into `server\.env.local` (gitignored). The question
banks are built inside a Linux container (`Dockerfile.qb-builder`) because
Windows Application Control blocks RDKit on the host. Accounts are
`student@chem8c.test`, `instructor@chem8c.test` and `admin@chem8c.test`, with
passwords in `.env.local`. Open Torus through the tailnet URL, not
`localhost`, or LiveView sockets are refused. Details:
[`server/windows/README.md`](../server/windows/README.md).

### 6.4 Tests

From `oli-torus/`:

```bash
mix test test/oli/question_bank test/oli/question_bank_test.exs   # algorithm, pure + DB
mix test test/oli/dot test/oli_web/live/delivery/student          # DOT and student pages
```

The algorithm tests include simulated students and need no database for the
pure modules. Tests for the new UI (`learn_units`, `learning_profile_card`,
`student_workspace`, `dot_live*`, `learn_unit_data`) sit under
`test/oli_web/`.

## 7. Working agreements and known gaps

- **Remote `josh`** (`joshthechemist/chem8c-torus`) is fetch-only. Josh asked
  for changes as issues or pull requests, not pushes to his `main`.
- `torus_push.py` needs SSH access to Josh's server (`josh@mojave`) unless run
  with `--local`.
- No homework builder for ch27; no ch28 or ch29.
- Question Bank covers multiple-choice CHEM 8C banks only. Other question
  types and other courses (for example CHEM 001A) need a unit mapping first.
- Banks carry no hint text or retry yet, so those profile signals stay neutral.
- Prerequisite links between concepts are supported by the selector but none
  are defined.
- The unit re-check is built in, not the graded Torus Unit Checkpoint
  (the checkpoint score is folded in by Course sync, but does not replace it).
- `README.md` and `COURSE-README.md` link to `question-banks/README.md`,
  `textbook/README.md` and `server/README.md`, which are not in this repo.
