# Real Chem research plan: grouping students and giving each one better questions

**For:** Evan Matute (UCR, Biochemistry, University Honors)
**With:** Prof. Joshua Hartman (UCR Chemistry)
**Written:** 2026-12-13, the night before the Dec 14 Zoom with Prof. Hartman
**Status:** a plan, not results. Nothing here has been run on real student data.

---

## 0. The short version

**Your question:** *How can we use the questions students answer to sort them into groups and understand them, and how can AI give each student more questions they can actually learn from?*

Real Chem already collects the raw material (every answer, every wrong choice, how long it took, how often someone asked the tutor for a hint). What is missing is a way to **check whether the groupings and predictions mean anything**. That check is the research. Building more features is not.

**Recommended first experiment: "One number or many?"**

> For each student we can compute one overall ability number, or a vector of skill scores (one per concept, 23 concepts in the current bank). Does the skill vector predict later results (a unit checkpoint or an exam) *better* than the single number?

- If **no**, "groups of students" are mostly just "high, middle and low", and a simple ability score is enough.
- If **yes**, there is real structure to find, and clustering and per-concept practice are worth the effort.

It needs no AI, no new app code and no student names. Run it on **simulated students first** (winter break, about 20 hours), then on a **real anonymized export** once Prof. Hartman and the IRB agree (section 7).

**Three things to know before you talk to anyone** (details in section 1.3):

1. The app picks which questions each student sees, so the data is *not* a random sample of answers. Naive statistics will mislead you.
2. The ten "learning types" in the app are a hypothesis, not a finding. The research on matching teaching to "learning styles" is weak. Treat it as something to test, not something to assume.
3. "AI can predict grades using research data" is a bigger claim than you can support today. Section 3 gives a version you can defend. Also, data only counts as *research* data after the IRB says so (section 5).

---

## 1. Where things stand

### 1.1 What exists in this repo

| Piece | What it does | Where |
|---|---|---|
| **Mastery** | For each concept, keeps a Beta(a, b) estimate of "chance this student gets it right". Recent answers count more (each old answer shrinks by 0.9). Schedules spaced review (1, 2, 4, 8, 16, 32 days). | `Oli.QuestionBank.Mastery` |
| **Style** | Rolling averages: hint use, speed, accuracy by question kind, whether reading first helps. Silent until 4 answers. | `Style` |
| **Strategy** | Three settings per student (review share, "needs work" threshold, when to show explanations). Each is a small bandit (it tries options, keeps what gave the best unit gain, explores 20% of the time). | `Strategy` |
| **Selector** | Chooses the 10 diagnostic questions and each practice set of 5: weakest concepts first, a share of due reviews, some variety. Can re-balance mid-set. | `Selector` |
| **Profile** | Bundles all of the above per student and keeps unit history (diagnostic, re-check, gain). | `Profile` |
| **Learning profile and Classifier** | Scores each student against 10 "learning types" (visual, arrow-pushing, worked-example, and so on) from answers and tutor-chat cues. Optionally asks Claude for a refined read. | `LearningProfile`, `Classifier` |
| **DOT** | Socratic tutor with a 3-step hint ladder. Reads Question Bank history. | `Oli.DOT` |
| **Question data** | 339 questions across 7 units and 23 concepts (kinds: concept 199, exam 75, mechanism 35, synthesis 30), plus **140 authored variants** (10 learning types x 14, labelled intro 20 / core 88 / challenge 32). All 4-choice multiple choice. | `priv/question_bank/*.json` |

### 1.2 What data the system actually records

| Table | Columns that matter for research |
|---|---|
| `question_bank_responses` (one row per answer, append-only) | user, section, unit, phase (diagnostic / practice / recheck), concept, question key, **choice** (which option they picked), correct, attempts, hints used, seconds, timestamp |
| `question_bank_profiles` (one row per student per course section) | the whole profile as JSON (mastery per concept, style, strategy, unit history, learning profile) |
| `dot_conversations`, `dot_messages` | messages, hint-ladder level, and a `profile_snapshot` saved with each reply |

Two caveats:

- **Hartman's server probably does not have these tables.** They were added in this fork. His server most likely runs upstream Torus, whose own attempt tables hold the checkpoint answers (selected option, score, timestamp). Ask what his server records (question 3 in section 8). `CourseSync` already shows how to join Torus attempts to the question map through each activity's `legacy.id`.
- **The tutor-chat text is the most sensitive field in the system.** Research exports should carry *counts only* (messages per week, deepest hint level), never the text.

### 1.3 Honest limits of the current design (the research opportunities)

1. **Selection bias.** The Selector shows weak concepts more. So "answered 40 questions on aldol chemistry" means *struggled* there, not *practiced a lot*. Any model trained on raw counts or accuracy is partly measuring the Selector's own choices. Fix: log *why* each question was chosen, and randomize a small share (about 10 to 20%) of picks so we can measure things cleanly.
2. **Item difficulty is invisible to the Selector.** It reads `difficulty_target`, but that setting is the *student mastery level* that counts as "needs work". It is not a property of a question. The `difficulty` tags on the 140 variants are hand-written guesses and nothing reads them. Items are treated as equally hard. IRT (section 2) measures real difficulty.
3. **The "gain" signal is noisy.** Gain is re-check minus diagnostic, 10 questions each. For a student with a true 60% rate, one 10-question score has a standard deviation of about 0.155. The *difference* of two such scores has one of about 0.22, which is bigger than most real learning gains. The Strategy bandit tries to learn from this signal with at most 7 units per student and 18 setting combinations, so **it cannot learn much per student**. Better: pool information across students (a "hierarchical" model: each student's settings are pulled toward the class average) or test one setting at a time with randomization.
4. **Self-selection.** Question Bank practice is ungraded and optional. Students who practice are probably already more motivated. A model that finds "practice predicts grades" has not shown that practice *causes* better grades.
5. **The ten learning types are unvalidated.** Reviews of the "learning styles" literature (Pashler, McDaniel, Rohrer and Bjork, 2008, worth re-reading before you cite it) found no good evidence that matching teaching format to a student's preferred style improves learning. Practices with stronger support are matching *difficulty* to the student, spacing, retrieval practice and targeting specific misconceptions. The heuristic classifier's labels also have no accuracy check. So build the plan around ability, difficulty and misconceptions, and turn the learning types into an **A/B-testable hypothesis**: "Do students do better when the question *format* matches their detected type?" Plan to find out that it may be no.
6. **Cloud calls.** When enabled, `Classifier` and `Advisor.Claude` send student-derived profile numbers to a cloud model, and the DOT `claude` responder sends the student's *chat messages* to Anthropic. That is fine for tests. For real students it needs Hartman's and UCR's approval first (section 5).

### 1.4 Words explained once

- **Item**: one question. **Concept**: a topic tag like `bank_aldol`. **Unit**: one of the 7 course units.
- **Mastery vector**: one student's list of 23 concept scores, such as (0.8, 0.4, 0.9, ...).
- **IRT (Item Response Theory)**: a model that gives each *student* an ability number and each *item* a difficulty number. It is the same idea as scoring a chess player and a puzzle on the same scale.
  - **1PL / Rasch**: difficulty only.
  - **2PL**: also gives each item a "discrimination" (how sharply it separates strong from weak students).
- **Logit**: the unit IRT uses. A student whose ability equals the item's difficulty has a 50% chance (ignoring guessing). One logit above that is about 73%.
- **Clustering (k-means, GMM)**: letting a computer group similar students. k-means makes hard groups. A **Gaussian mixture model (GMM)** gives each student a *probability* of belonging to each group.
- **Knowledge tracing (BKT / DKT)**: models that update "does the student know this skill?" after every answer. **BKT** is Bayesian and has few settings. **DKT** is a neural network that needs far more data.
- **Calibration**: when a model says "70% chance", about 70% of such cases should actually happen.
- **AUC**: a 0.5-to-1 score for how well a model ranks people (0.5 is a coin flip).
- **Leakage**: accidentally giving the model information from the future or from the answer.
- **Held-out data**: data the model never saw while it was built. It is the only honest test.
- **Distractor**: a wrong answer option. **Misconception tag**: a label such as "treats a carboxylate as a stronger base than an alkoxide".

---

## 2. Student grouping

### 2.1 Options and trade-offs

| Method | What it gives you | Data it needs | Good | Bad |
|---|---|---|---|---|
| **Mastery vectors + clustering** (k-means / GMM) | Groups of students with similar strengths ("strong on mechanisms, weak on stereochemistry") | A few hundred students, 5+ answers per concept each | Easy to explain; works with the data Real Chem already has | Always returns clusters even from pure noise. Needs stability and null tests (below). Concepts a student never saw are missing, not zero |
| **IRT (Rasch, then 2PL)** | Ability per student and difficulty per item on one scale; flags bad items | Tens of answers per item for Rasch, hundreds for 2PL | Fixes "all questions look equally hard" (limit 2). Handles different students seeing different questions. Needed later to calibrate AI-written items | One ability number can hide structure. Adaptive picking makes some items rare. Assumes one skill (check by fitting per-concept models) |
| **Elo or PFA** (online rating updates) | Streaming ability plus difficulty estimates, easily explained | Hundreds of students | Simple and fast. Good bridge to knowledge tracing | Less statistically careful than full IRT |
| **Bayesian Knowledge Tracing (BKT)** | Per-skill "learned yet?" with slip and guess rates | Hundreds of students, skills mapped to items | Interpretable, small data friendly, fits the existing Beta mastery idea | Needs a clean skill-to-item map. Skills assumed independent |
| **Deep Knowledge Tracing (DKT)** and relatives | Strong next-answer prediction | Thousands of students, ideally tens of thousands of answers each | Best accuracy on big datasets | A class of a few hundred will overfit. Hard to explain. Not recommended here |
| **Misconception tags from wrong answers** | "Which specific wrong idea did they have?" | Each distractor labelled once by an expert | The most chemistry-meaningful output; gives the tutor something concrete to say | Labelling takes expert time. Start with the 30 most-missed items only |

### 2.2 Recommended start (in this order)

1. **Rasch fit.** Fit a 1PL model on all answers (`correct ~ student + item`). It is just a logistic regression with one dummy per student and per item, so no special software is required. Check the item difficulties against the authored intro/core/challenge labels: if they disagree, that is a finding.
2. **Concept skill vectors.** For each student, estimate a skill per concept. Use shrinkage (pull toward the class average when a student has few answers). The existing Beta mastery is a fine first version; compare it with per-concept Rasch.
3. **Cluster the vectors** with a GMM, trying 1 to 6 groups, and run the **three checks that make clusters real**:
   - **Stability:** re-cluster on random 80% subsets. Do the same students stay together (adjusted Rand index above about 0.7)?
   - **Null test:** shuffle each student's answers across items, re-cluster, and compare. If shuffled data clusters just as nicely, the real clusters are not special.
   - **Usefulness:** do the groups predict something *new*, such as the next unit's checkpoint, beyond the one-number ability? This is the "One number or many?" experiment from section 0.
4. **Misconception pass.** Take the 30 items with the lowest accuracy, count which distractor is picked most, and ask Prof. Hartman to name the misconception behind it (about 10 minutes per item). Later, wrong-answer *patterns across items* can feed a "common misconception" group.
5. **Only if 1 to 4 say there is structure:** try BKT per concept, and compare against the IRT and Beta mastery on predicting the *next* answer (held-out by student).

Do **not** start with deep learning or with the ten learning types. Add them to step 3 as extra features only after you can show they help.

---

## 3. Predicting grades or at-risk status

### 3.1 What to say you are doing

Replace *"AI can predict student grades using research data"* with something you can defend:

> **"We are testing how well practice-question activity in the first few weeks predicts who will struggle later, beyond what an instructor already knows from the first checkpoint, and whether those predictions are reliable, calibrated and fair."**

That is a real question with a real baseline, and "no, it adds little" is a publishable-quality answer. It also avoids overclaiming to the two professors. A short, honest clarification on Dec 14 helps: "the project is exploring whether practice data can help identify students who may need support, and checking how reliable that is."

### 3.2 Define the target before you look

- **Target (pick one in advance):** (a) did the student finish below a set level on the **final exam** (for example the bottom 20%), or (b) a final-exam score. Use a **course outcome that is not built from the same questions you use as features.**
- **Leakage warning:** Real Chem checkpoints are 5% of the course grade. If the *final grade* is the target and checkpoint scores are features, the model is partly predicting itself. Use exam scores (or final grade *minus* the checkpoint component) as the target.
- **As-of snapshots:** build the features exactly as they stood at the end of week k (for example 3, 5, 8), and predict from only that data. A model trained on full-quarter data will look great and be useless at week 3.

### 3.3 Features (from the data in section 1.2)

| Group | Features |
|---|---|
| Practice volume | Questions answered, active days, spread over the weeks (spacing), practice vs. night-before cramming |
| Performance | First-attempt accuracy overall and per unit, diagnostic score, re-check score, gain, per-concept skill from section 2, IRT ability |
| Behavior | Median seconds per question, hint use, retry recovery |
| Tutor use | Number of chats, deepest hint-ladder level reached, per week (**counts only**) |
| Context | The *first checkpoint score* (the baseline benchmark, see below), lecture section |

Keep it to about 10 to 20 features. A class of a few hundred supports few.

### 3.4 Model ladder (stop climbing when the next rung does not help)

| Rung | Model | Why |
|---|---|---|
| 0 | Predict the class average (or "same rank as the first checkpoint") | The floor everything must beat |
| 1 | **Running grade to date** | What the instructor already knows for free. If your model cannot beat this, it adds nothing |
| 2 | **Logistic regression** (regularized) on 10 to 20 features | Explainable, hard to overfit |
| 3 | **Gradient boosting** (for example XGBoost or LightGBM) | Only if it beats rung 2 on held-out students by a meaningful margin |
| 4 | Neural nets, knowledge tracing as features | Only with much more data |

### 3.5 How to check the predictions are reliable

This is the same discipline you will ask Prof. Duran about (section 6 has the bridge).

1. **Hold out by student.** All of one student's rows go in train *or* test, never both. Use repeated grouped k-fold (for example 5 folds x 20 repeats) and report the spread, not one number. With a few hundred students, the confidence interval will be wide, so report it.
2. **Hold out by time.** Train on weeks up to k, test on week k+. Plus a final, untouched test set of students that you open **once**.
3. **Hold out by term** (the real test). One term cannot do this. The moment a second term exists (a past term on Hartman's server, or next term), train on one and test on another. If accuracy drops, the model learned that term, not students.
4. **Calibration.** Plot predicted risk against observed rate in bins (a reliability diagram) and report the Brier score and ECE. A model whose "70% at risk" really means 70% is more useful than a higher-AUC model that cannot be trusted. Recalibrate (Platt or isotonic) if needed.
5. **Skill versus baseline.** Report the *improvement over rung 1*, not raw accuracy. Report AUC, precision-recall and **precision among the top 10 to 15% flagged**, since an instructor can only help so many students.
6. **Permutation and shuffle tests.** Shuffle the target. Performance should fall to chance. If it does not, you have leakage.
7. **Fairness checks.**
   - Compare false-negative rate (missed at-risk students), false-positive rate and calibration **across groups you legitimately have**: lecture section, prior-course background, transfer or first-year status, device or time-of-day patterns. Use bootstrap confidence intervals, because small groups give noisy numbers.
   - Institutional equity fields (first-generation, Pell, race/ethnicity) live with UCR institutional research, not in Torus. Only analyze them if Prof. Hartman and the IRB approve getting them. Never *infer* a protected attribute from other data.
   - A model can be fair on these checks and still be misused. Predictions should trigger **offers of support** (an email, office-hours invite), not grade decisions, and should not be shown to students unreviewed (self-fulfilling label risk).
8. **Drift.** After deployment, keep checking calibration each term, because new questions and new teaching change the data.

---

## 4. AI-generated questions at the right level

### 4.1 Where "right level" comes from

Today each concept gets more questions when it is weak (Selector), but it never asks "is this question too easy or too hard for this student?" Once IRT gives every item a difficulty number *b* and every concept-skill an estimate *theta*, the Selector can predict `p = chance of a correct answer` for any (student, item) pair. A practice-friendly aim is **about 70 to 85% expected success**. Learning-science work (for example the 2019 "85% rule" paper) points to a moderately high success rate, but the best value for organic chemistry is unknown. Make it a Strategy setting so the bandit (or better, a randomized test) can find it.

### 4.2 Pipeline for new items

| Step | What happens | Gate |
|---|---|---|
| 1. Spec | A request: unit, concept, kind, target difficulty (intro/core/challenge), the existing JSON fields (stem, 4 choices, `correct_choice`, feedback, 2 hints, `learning_types`) | Request must name a concept in `question_map.json` |
| 2. Generate | **Qwen4 35B-A3B** (best drafting score in your benchmark) writes the question. **Gemma 4 26B** produces the strict JSON. Both run on the EVO-X2 (Ollama, tailnet only). Include 2 to 3 existing questions as style examples, but keep question content local | JSON must match the variant schema (code check) |
| 3. Automatic chemistry checks | Parse every SMILES with RDKit (the repo already uses it); check the formulas and atom balance; check that exactly one option is correct; check distractors are different from each other and from the key; check no duplicate of an existing item (text similarity) | Any failure: discard |
| 4. Independent solve | Have two or three *different* models answer the question blind. Keep it only if they agree with the key. **Agreement is not proof of correctness** (models share mistakes), so this step only filters, it never approves | Disagreement: flag for human review |
| 5. Expert review | Prof. Hartman (or a TA) reviews each remaining item against a 5-point checklist: chemistry correct, one best answer, distractors plausible, wording clear, difficulty label sensible. Review 100% at first; once about 95% pass, sample | Reject or edit |
| 6. Field test | Add approved items to practice **unscored**, randomly assigned (not Selector-chosen, so every item gets data from comparable students) | Wait for enough answers |
| 7. Calibrate | After roughly 30 answers you can place an item to within about 1 logit, and roughly 100 for about 0.5 logit (a standard rule of thumb for Rasch, worth re-checking). Fit IRT with existing items as anchors | Keep if difficulty is in range, **discrimination is positive**, each distractor is picked by at least about 5% and is picked *less* by strong students than weak ones |
| 8. Release or retire | Items that pass become normal items with a measured `b`. Items with a flat or negative item-total correlation are retired | |

**What stays true for privacy:** steps 1 to 5 use no student data at all, only the question bank. Keep everything on the EVO-X2. Student data must never go to a cloud model without Prof. Hartman's written approval. The question bank is also Prof. Hartman's content, so ask before sending it to *any* outside service.

### 4.3 How the existing Selector would use them

No new idea is needed, only a few extra fields and one scoring term:

- Add `b` (measured difficulty) and `source` (`canvas`, `variant`, `generated`) to the candidate maps the Selector already receives.
- In practice-set scoring, add a term that prefers items whose predicted success `p` is close to the target band, on top of the existing "weak concept" score.
- The existing diagnostic logic still covers every concept first. New generated items enter through the field-test lane (step 6) until calibrated.
- `Strategy` gets one new setting, **target success rate** (for example 0.65, 0.75, 0.85), alongside the three it has.
- `rebalance_selector` (mid-set re-balancing) already reacts to a miss; it can use `b` to drop to an easier item on the *same concept* after a miss.

None of this is built now (this plan changes no app code). It becomes a follow-up branch once calibrated difficulties exist.

---

## 5. Ethics and approvals

**This section is a student's reading of the rules, not legal advice. Prof. Hartman and UCR's research office decide. Ask them, and write down what they say.**

### 5.1 Who owns what

- The data (grades, answers) belongs to the **course and the university**, controlled by Prof. Hartman as instructor. Evan has no server access and should not get any. **Hartman owns data access.** Evan's role is to write the analysis and Hartman (or a person he designates) runs the export.
- The question bank is Prof. Hartman's content (the private repo says so). Ask about authorship and credit now, before work piles up.

### 5.2 FERPA (the federal student-records law)

- Individual student grades and answers are "education records".
- Two common routes to let a student helper work with them: (1) the university treats Evan as a *school official with a legitimate educational interest* under his supervision, or (2) the data is **de-identified** before Evan sees it. A name or ID removed is not enough if the combination can still point to one person (a small section, a rare grade pattern, exact timestamps).
- Evan is also a **classmate of the students in the data**, and appears to have taken this course himself (confirm with Prof. Hartman). Practical consequences:
  - Get pseudonymous IDs only; never names, emails or student numbers.
  - Round or shift timestamps, and drop rare values, so nobody can be "recognized".
  - Suppress any group smaller than about 10.
  - Do not look up or discuss individual students, and flag your **own** row so you can exclude it from analysis.
  - Never re-identify, even for curiosity. Put that promise in the data agreement.

### 5.3 Does this need IRB approval?

**Probably yes before you publish, present outside UCR, or put results on a CV as research.** The Common Rule treats work "designed to contribute to generalizable knowledge" as research, and anything with human subjects needs the IRB's *determination*, even if it ends up exempt.

- Likely **exempt** paths (the IRB, not Evan, decides): analysis of de-identified existing course data, or testing teaching approaches in a normal classroom, are both commonly exempt (45 CFR 46.104(d)(1) and (d)(4), as I understand them). *Exempt* still means filing and getting a written determination.
- The adaptive **pilot** (Phase 2, section 7) is an intervention on students, so expect more scrutiny: informed consent or an approved waiver, an opt-out, and no one disadvantaged in grading.
- **Order matters.** Get the determination *before* analyzing real data. Analysis done first often cannot be approved afterwards.
- Evan will probably need research-ethics training (often through CITI) before being added to the study, with Prof. Hartman as the principal investigator. Ask what UCR requires for undergraduates.
- Until a determination exists, **call it "a data exploration"**, not "research data", in emails.

### 5.4 Other commitments to make explicit

- **No student data to cloud AI** (including the app's `Classifier`, `Advisor.Claude` and DOT `claude` responder) for real students without approval. In production, keep those settings off unless Prof. Hartman and UCR say otherwise.
- **Tutor chat text stays in the app.** Exports carry counts only.
- **Predictions support students, they do not grade them.** No automatic labels shown to students, no effect on course grades.
- **Digital Promise:** your mentor work there is separate from this project, and Prof. Hartman's data and question bank are not yours to share. A fair, safe contact is a conversation about *design and ethics* ("is it sound to build on learner-type labels? what would a fair evaluation look like?") with Vanessa Peters Hinton, using no data, no screenshots of private questions and nothing identifying students. Their learning-sciences and learner-variability work is a plausible interest area, but check their current projects yourself and ask Prof. Hartman before describing the project outside UCR.
- **Version your analysis.** Keep a dated analysis plan (Phase 0, task 8) so you cannot quietly change the question after seeing the answer.

---

## 6. For the Dec 14 meeting with Prof. Duran (bridge)

You said you care about "how do we check predictions are reliable." The same checklist works for plant disease forecasting and for student at-risk models. Ask Prof. Duran how each item looks in his world:

| Reliability question | Here | Plant forecasting (ask him) |
|---|---|---|
| What is the *baseline* a model must beat? | Running grade to date | Last season, or "same as yesterday"? |
| What is the right *hold-out*? | By student, then by term | By field or site, then by year? |
| Is there *leakage*? | Features from after the prediction time | Weather data from after the forecast date? |
| Are the probabilities *calibrated*? | "70% at risk" should happen ~70% of the time | Does a "70% outbreak risk" behave like 70%? |
| How uncertain is the *score itself*? | Wide intervals with a few hundred students | How many seasons or sites does he have? |
| What *drift* happens? | New questions, new term | Climate change, new varieties? |
| What does a *wrong* prediction cost? | A student missed or a student mislabeled | A missed outbreak versus a needless spray? |

(This parallel is general machine-learning practice, not a description of Prof. Duran's methods, which I have not seen.)

---

## 7. Phased roadmap

### Overview

| Phase | Data | Needs approval? | When |
|---|---|---|---|
| **0. Simulated students** | Made-up | No | Winter break (about Dec 15 to Jan 3; check the UCR calendar) |
| **1. Anonymized export** | Real, de-identified, from Hartman | Yes: Hartman's agreement plus an IRB determination | Winter quarter (Jan to Mar 2027), after approvals |
| **2. Pilot in a course** | Real, with changed practice | Yes: IRB, consent or waiver, instructor | Spring 2027 at the earliest |

Phase 0 results prove the **code works**, not that anything is true about real students. Do not quote them as findings.

### Phase 0: build and test with simulated students

*Goal: a working, tested analysis pipeline and a frozen plan, so real data is analyzed once, correctly.*

**Setup:** put Python code under a new top-level `research/` folder (not inside `oli-torus/`), so the app stays untouched. The existing `simulation_test.exs` simulates students in Elixir for testing the algorithm; yours is a separate Python simulator for *analysis*.

| # | Task | Hours |
|---|---|---|
| 0.1 | Read the five modules plus `question-bank-algorithm.md`. Draw a one-page "how a student's answer flows into the profile" diagram | 4 |
| 0.2 | Flatten `question_map.json` and `learning_type_variants.json` into one table (id, unit, concept, kind, learning type, authored difficulty). Look at the counts per concept | 3 |
| 0.3 | **Student simulator:** each student has a true ability per concept and planted groups; a 25% guess rate (4 choices); the learning rate; optional Selector-like picking; optional "learning-type matching helps by X" (set X to 0 and to a small value); a final exam that depends on ability plus noise | 8 |
| 0.4 | **Rasch/2PL fit** and a recovery check: do estimated difficulties and abilities match the planted ones (correlation above 0.9 with realistic data)? What happens when the Selector decides who sees what? | 6 |
| 0.5 | **Grouping:** cluster the vectors, test stability (ARI), run the shuffled-null test, recover planted groups. Include a case with *no* planted groups, to see how the checks respond | 6 |
| 0.6 | **Prediction pipeline:** as-of-week features, rungs 0 to 2 (and 3), grouped cross-validation, calibration plot, subgroup error table. Plant a biased subgroup and confirm the fairness check catches it | 9 |
| 0.7 | **Question-generation pilot:** 10 concepts x 3 items on the EVO-X2 through gates 1 to 5; send the survivors to Prof. Hartman in a simple review sheet. Record the pass rate at each gate | 8 |
| 0.8 | **Analysis plan (2 to 3 pages, dated):** research questions, target, features, metrics, success thresholds, what you will do if results are null. Freeze it before real data | 4 |
| | **Total** | **48 (about 16 hours a week over 3 weeks)** |

*Minimum version if time is short (about 20 hours): 0.2, 0.3, 0.4 and 0.8. That is enough to run "One number or many?" on simulated data and to have a frozen plan.*

### Phase 1: anonymized export from Prof. Hartman

*Goal: answer "One number or many?" on real data, then the grouping and prediction questions, with the checks from sections 2 and 3.*

**Before it starts (get approvals; Evan can prepare during winter break):**

- Dec 14: ask Prof. Hartman the questions in section 8 and the data agreement he prefers.
- Ask Prof. Hartman to start the IRB determination (he is the PI). Draft the description for him: *about 3 hours.*
- Complete research-ethics training if UCR requires it: *about 4 hours.*

**Request (Appendix A has the column list):** a read-only, **pseudonymized** export that Prof. Hartman or someone he designates produces, with IDs scrambled using a secret only he holds. Course outcomes, per-answer responses (including which wrong option was chosen), item metadata, and weekly tutor-use counts. Nothing with names, emails, student numbers or chat text.

| # | Task | Hours |
|---|---|---|
| 1.1 | Data audit: rows per student, missing values, duplicates, weird timestamps, how many students have any Question Bank data, how many terms exist. Write down every issue | 6 |
| 1.2 | Descriptive stats only: participation by week, score distributions, items by accuracy. **No modeling** until 1.1 is clean | 6 |
| 1.3 | Real Rasch fit; compare real difficulties with the authored intro/core/challenge labels | 8 |
| 1.4 | "One number or many?" exactly as in the frozen plan | 6 |
| 1.5 | Clustering with the three checks (section 2.2); misconception pass on the 30 most-missed items with Prof. Hartman | 10 |
| 1.6 | At-risk prediction at weeks 3, 5, 8 against the ladder, with all the checks in section 3.5. Open the final test set once | 12 |
| 1.7 | Write the results: what held, what did not, honest intervals, limits. Share with Prof. Hartman *before* anyone else sees it | 10 |
| | **Total** | **about 58 (about 5 hours a week over the winter quarter)** |

### Phase 2: pilot in a course

*Goal: test whether the adaptive practice (difficulty-matched and calibrated AI-assisted items) helps, not just predict.*

**Design suggestion: within-student comparison.** A class of about 150 to 250 is too small to detect a modest effect by splitting students into two groups (a standard sample-size calculation says about 175 *per group* to detect a "small to medium" effect of 0.3 standard deviations with 80% power). Instead, give *every* student both kinds of practice on *different matched concepts*. For each student, randomly choose which of two matched concepts gets adaptive practice and which gets the standard version, then compare later checkpoint or exam items on each concept. Every student gets the new help somewhere, and the comparison uses each student as their own control. This also removes the self-selection problem (limit 4), as long as the *assignment* is random.

Additional design rules: randomize a small share of Selector picks (limit 1), preregister the outcome before the term starts, keep practice ungraded so nobody is penalized for the experiment, include an opt-out, and stop if anything looks harmful.

| # | Task (winter break and quarter, before the pilot term) | Hours |
|---|---|---|
| 2.1 | Write a 3-page protocol: question, design, outcome measures, sample size, consent or waiver, opt-out, stopping rule | 8 |
| 2.2 | Define the Selector changes needed (item difficulty field, target success rate, a randomized slice, logging *why* each item was chosen). Write them as a spec for a *later* branch. This plan changes no app code | 4 |
| 2.3 | Define the generated-item field-test lane and how many items per concept you need | 3 |
| | **Total before the pilot** | **15** |

Running the pilot, building those app changes, and getting full IRB review come after approval. Do not run anything on real students before then.

---

## 8. Questions to ask Prof. Hartman

**The five to ask first on Dec 14 (they unblock everything else):**

1. **Is this a good use of your data, and will you be the PI and own data access?** (Evan does not touch the server.)
2. **Will you start the IRB determination or tell me whom to ask at UCR, and what training do I need?** Can I get approval before I see any real data?
3. **What does your Real Chem server actually record?** Per-answer rows with the *option chosen*? Timestamps? Time on question? Does it keep the **adaptive Question Bank tables from my fork**, or only standard Torus attempts?
4. **How many terms and how many students?** Are the questions the same across terms? Is any term already finished and closed?
5. **What outcomes exist?** Final exam, midterm, checkpoint scores per unit. Can the export leave out the checkpoint component of the grade so the target is clean?

**Then:**

*Data and privacy*
- Who creates the export, and can they scramble the IDs with a secret you keep?
- Is there anything UCR requires beyond FERPA for sharing this with an undergraduate (a data-use agreement, a signed confidentiality form)?
- I was a student in this course. How should I handle my own row and the fact that I know classmates? Should I be excluded from analysis?
- Are first-generation, Pell or similar fields available through UCR, and is it appropriate to ask for them for fairness checks?

*Course and content*
- How are the 7 units, the concept tags and the authored intro/core/challenge labels decided? Can I treat them as a rough guide only?
- Are you comfortable with local AI drafting new questions from your bank on a private machine (nothing leaves it)? Will you review them?
- Who owns the question bank and the generated variants, and how should credit and authorship work if this becomes a poster or paper?
- May I say the project is a *data exploration* until the IRB decides, and what may I tell Digital Promise and other professors?

*Deployment*
- Would you ever run the adaptive Question Bank (my fork) in your course, and what would it take on your side (a Torus upgrade, hosting changes)? Which cloud AI services are allowed with real students, if any?
- Are you open to a pilot where each student gets adaptive practice on only *some* concepts, so everyone benefits and a fair comparison is possible?

*Direction*
- What would be most useful to *you* as an instructor? (Flagging students early? Better questions? Finding bad questions?) Let that pick the first result.

---

## 9. CV wording

Use only what is true on the day you send it. This is **in progress**, and the system was built with AI coding assistants, so be ready to explain every part in an interview (Phase 0 task 0.1 is how you get there).

1. **Adaptive practice system (built, not yet used with real students).**
   *"Built a prototype adaptive practice and tutoring system for organic chemistry on the open-source OLI Torus platform (per-student mastery model, question selector, Socratic hint tutor), developed with AI coding assistants and tested on simulated students."*
2. **Research project (in progress).**
   *"Developing, with Prof. Joshua Hartman (UCR Chemistry), a research plan to group students by skill from practice-question data and to test how reliably early practice data flags students who may need support; building a simulated-student test bed and a pre-specified analysis plan ahead of IRB review and an anonymized data set."*
3. **Question generation (use after you finish task 0.7).**
   *"Piloting AI-assisted generation of practice questions using locally hosted open models, with automated chemistry checks, instructor review and item-response-theory calibration."*

**Do not write** until it is true: "predicted grades with X% accuracy", "improved student outcomes", "IRB-approved", "published", "deployed to N students", or anything that says the model *works* on real students.

---

## 10. What I could not check

- How many students and terms exist, and what Prof. Hartman's server logs.
- UCR's exact IRB, training and data-sharing process (the legal citations above are my understanding; verify with the research office).
- UCR's winter break dates.
- Digital Promise's current projects (I know them only in outline).
- The effect sizes and sample-size rules of thumb above are standard numbers for planning. Re-check them with a statistician (Prof. Hartman or a stats TA) before relying on them.
- The repo was read at commit `8f8189e`. If the Question Bank changes, re-read section 1.

---

## Appendix A: suggested columns for an anonymized export

Prof. Hartman (or his designee) creates it. None of it should contain names, emails, student numbers, birthdates, IP addresses or tutor-chat text.

**`students.csv`** (one row per student per term)
`pid` (scrambled ID), `term`, `lecture_section`, `exam1_pct`, `exam2_pct`, `final_exam_pct`, `checkpoint_u1_pct` ... `checkpoint_u7_pct`, `final_course_pct` (optional), `is_evan` (flag for exclusion)
*Optional, only with approval:* class standing, prior-course grade band, first-generation or financial-aid flag.

**`responses.csv`** (one row per answer)
`pid`, `item_id`, `unit`, `concept`, `phase` (diagnostic, practice, re-check, checkpoint), `attempt_no`, `choice_selected`, `correct`, `seconds`, `hints_used`, `day_offset` (days since week 1 start; **no exact timestamps**), `hour_bucket` (morning, afternoon, evening, night)

**`items.csv`** (one row per question)
`item_id`, `unit`, `concept`, `kind`, `learning_types`, `authored_difficulty`, `source` (canvas, variant, generated), `correct_choice`, number of choices

**`tutor_weekly.csv`** (counts only)
`pid`, `week`, `n_chats`, `n_student_messages`, `max_hint_level`, `n_problem_links_opened`

**Rules:** groups smaller than 10 are not reported; rare values are binned; the scramble key stays with Prof. Hartman.

## Appendix B: skeleton for the analysis plan (task 0.8)

1. **Question** (one sentence).
2. **Hypotheses** and what result would make you drop each one.
3. **Data and exclusions** (decide them now).
4. **Target** and the as-of weeks.
5. **Models** (the ladder) and settings you will *not* tune after seeing the test set.
6. **Validation** (grouped, time, term) and the one-time final test.
7. **Metrics** and the *smallest improvement over the baseline that you would call useful*.
8. **Fairness checks** and which groups.
9. **Limits** you already know (self-selection, selection bias, one term).
10. **What you will do if results are null.** (You will report them.)

## Appendix C: sources worth reading (verify before citing)

- Pashler, McDaniel, Rohrer, Bjork (2008), *Learning Styles: Concepts and Evidence*, Psychological Science in the Public Interest.
- Wilson, Shenhav, Straccia, Cohen (2019), *The Eighty Five Percent Rule for optimal learning*, Nature Communications.
- Corbett and Anderson (1994), *Knowledge tracing* (BKT).
- Linacre (1994), *Sample size and item calibration stability* (Rasch sample-size rule of thumb).
- U.S. Dept. of Education, FERPA regulations 34 CFR Part 99; HHS Common Rule 45 CFR Part 46 (exemption categories in 46.104).
