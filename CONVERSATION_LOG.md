# Conversation Log — QM47400 Predictive Analytics, Spring 2027

Append-only. The Fall 2026 history lives in `../2026F_predictive_analytics_QM474/CONVERSATION_LOG.md`.

## 2026-10-27 — Edition started (Claude Code session from the Fall repo)

- **Davi's decisions for this edition:**
  - Same Mon/Wed/Fri pattern as Fall.
  - The Spring Undergraduate Research Conference is required (posters Tue Apr 13, 2027).
  - Poster-to-Product is kept, with funding to be confirmed.
  - Open review decisions stay as `[[PENDING …]]` placeholders.
  - Milestone instructions become PDFs in plain narrative.
  - All updates from the Fall course-material review are applied here.
- **Seeded** from the 2026F repo with `rsync`. Left out: history, renders, media, the private mirror, the archive, the administered midterm, and Fall's admin and announcements. Kept: `_adm/_instructor_page/`; Fall announcements as `_announcements/2026F_reference/`.
- **Calendar:** Purdue Spring 2027 is Jan 11 – May 1 (MLK Day Jan 18; spring break Mar 15–20). Verified on the Registrar page; the conference dates and the OURConnect Mar 1 abstract deadline come from the URC pages.
  - Fall is laid onto Spring week for week, with spring break inserted at week 10.
  - The final poster is due Sun Apr 4.
  - `scripts/build_2027S_calendar.py` is the single source of dates. It writes `schedule.qmd`, `_final_project/2027S/deadlines_2027S.csv`/`.md` (65 gradebook items) and the deadlines announcement.
- **Site:** re-dated `_quarto.yml`, `index.qmd`, `syllabus.qmd` (honors dates as placeholders; JMHC Feb 1 comes before H1), `README.md`, the `CLAUDE.md` mission, and the schedule-handout builder. Rendered locally; the Instructor page is sealed.
- **Announcements:** `_announcements/2027S/` holds 9 converted, 5 templated and 1 generated file; 5 Fall-only messages were dropped. The README there gives suggested send dates.
- **Milestone PDFs:** `_final_project/2027S/milestones/` has 19 PDFs (M00–M13, overview, peer review, conference, peer evaluation, Poster-to-Product). They are built by `scripts/build_milestone_pdfs.py` (pandoc → Typst), which checks dates against the CSV.
- **Open:**
  - Create the public GitHub repo + Pages and the private instructor/tasks companions; this needs Davi's go-ahead.
  - The Spring poster rubric.
  - Davi edits the official syllabus docx (`_syllabus/2027S/`).
  - The six questions in plan §6.
  - The notebook rollout after task #56's decisions.

## 2026-10-28 — GitHub repos, Pages and private companions (Claude Code, Davi's go-ahead)

- **Public repo:** `davi-moreira/2027S_predictive_analytics_QM474`, pushed. Pages serves `main` / `docs` at https://davi-moreira.github.io/2027S_predictive_analytics_QM474/ (HTTPS enforced). The Instructor page is served encrypted.
- **Pre-publish check:**
  - No commit contains the instructor password, the plaintext instructor page or `_adm/`.
  - No tracked text file contains a Fall 2026 roster name.
  - Student-data paths (grade exports, leaderboards) and the case-competition solution notebooks are gitignored and are not in the history.
- **Private instructor mirror:** `davi-moreira/2027S_predictive_analytics_QM474_instructor`, synced with 20 instructor notebooks, 21 guides, 96 quiz CSVs, 14 midterm cases, the Brightspace pages and the case-competition solution notebooks. The last of these are new: the sync now copies `_course_case_competition/**/*_instructor*.ipynb` to `case_competition/`. The sync script, the pre-commit hook (re-installed) and the Instructor tab now point at the 2027S repos.
- **Private tracker:** `davi-moreira/2027S_predictive_analytics_QM474-tasks` (label `course-task`), seeded with 15 setup tasks, #1–#15:
  - setup questions #1, rubric #2, review rollout #3, syllabus #4, Instructor tab #5;
  - room and times #6, TA team #7, Brightspace #8, announcements #9, competition #10;
  - midterm logistics #11, honors dates #12, P2P funding #13, OURConnect approvals #14, lecture briefings #15.

  Fall tracker #56 links to #2 and #3.
- **Links updated** to the 2027S repos in `CLAUDE.md`, `_project_docs/NOTEBOOK_TEMPLATE.md`, `TROUBLESHOOTING.md` and `COURSE_MATERIAL_WORKFLOW.md`.
- **Still open:**
  - The notebooks' Colab badges still point at the 2026F repo (rollout, #3).
  - The Instructor tab's content is still Fall's (#5).

## 2026-10-28 — Fall 2026 student-reported errata carried over

The Fall repo corrected student-reported errors in nb02, nb06 and nb07 and in the NB06/NB07 quiz banks
(NB06 Q23, Q24, Q27–Q30; NB07 Q19 now follow the benign-positive convention). The Spring copies were
byte-identical to Fall's originals, so the corrected files were copied over: three student notebooks
(`5a3db67`), plus the gitignored instructor notebooks, nb06/nb07 video guides and quiz banks (audit PASS),
synced to the private instructor mirror.

## 2026-11-24 — Spring 2027 setup in one push: rollout, competition, grading, P2P, videos, Brightspace (Claude Code, main + seven parallel sessions)

Davi asked for the course to be set up end to end, with sub-sessions, working non-stop. Contract for the parallel
sessions (decisions, file ownership, rules): `_adm/2027S_setup_2026-11-24/COORDINATION.md`; each session's report is in
`_adm/2027S_setup_2026-11-24/reports/`. Record of decisions: `_project_docs/QM47400_FullSemester_Plan_2027Spring.md` §7;
`DECISIONS.md` 17–19.

- **Davi's answers (same day):** Attendance 1% → **5%**, taken from **Quizzes 15% → 11%**; the Course Case Competition
  becomes a **group S&P 500 forecasting competition** replacing Bank Churn, with a **new nb18**; **nb16 Mon Mar 1, nb18
  Wed Mar 3, nb19 Mon Mar 8, Wed Mar 10 and Fri Mar 12 virtual**; the **midpoint peer evaluation is formative**
  (Sun Mar 7) and the final one graded (Fri Apr 30); **pilot two avatar videos first** (nb00, nb08); adapt P2P from
  the Fall 2026 version as run. Also: a **presentation at every TA/instructor meeting**; **no M09 poster draft = no
  conference**. Later in a side session: **Brightspace instructions only as an attached PDF**; peer evaluations on Qualtrics.
- **Model-comparison rollout (sessions rollout-core, rollout-trees, rollout-early, sp500-competition):** all 18
  notebooks converted to Amendment 1/2 + D11/D12, instructor first, executed headless, gates clean
  (`audit_cv_first.py` RESULT: PASS with the new data-roles check; nb18 is no longer an authorized test-set use).
  Open review decisions defaulted to the plan's recommendations (D2, D3, D4, D6, D7, R1, R7, R12) — tracker #18 to
  confirm. Champions as executed: MedScreen `LogisticRegression(C=1)` (robust); HomeValue the default random forest
  (tuned GBM unresolved, margin-sensitive at δ = 0.005). nb07 gains Brier + reliability (Section 6); nb19 compares an
  MLP with the nb14 champions via `compare_paired`. Guides, Brightspace pages, rule files (CLAUDE.md, doctrine,
  DECISIONS 14 addendum, 17, 18, 19, template, troubleshooting, workflow.qmd) updated. Quiz banks of record now
  `_quizzes/2027S/` (16 masters, 460 questions, all 62 files PASS). Midterm banks: rollout-core pass (see its report §6).
- **Competition (sp500-competition):** `_course_case_competition/2027S/` — quantile forecasts of cumulative log returns
  at 1/5/10/15/20 trading days, scaled pinball loss vs random walk; Kaggle cannot rescore after launch, so Kaggle hosts an
  ungraded practice round and the live round (Mar 29 – Apr 23) is host-scored; FRED not used (its terms bar ML use).
  Grade 15 live forecast · 45 method notebook · 20 memo · 20 peer. Instructions PDF built. Codex partner run stopped
  on credits (salvaged, verified).
- **Poster-to-Product (p2p-spring):** Purdue gives students Google Antigravity, Microsoft 365 Copilot Chat and GenAI
  Studio at no cost; Spring P2P builds on those, no paid seats by default. Launch Sprint Wed Apr 14 – Fri Apr 30, Round
  03 Sprint Reviews with a team presentation, Demo Days Apr 28 and Apr 30; 12 P2P gradebook items in the calendar.
  Plan `_adm/_qm474_poster_product/2027S/P2P_PLAN_2027S.md`.
- **Main session:** calendar (`build_2027S_calendar.py`: 77 items, 18 key dates), syllabus (weights, iClicker policy,
  competition, peer evaluations, presentations, gate, P2P, midterm format 15 × 4), 20 milestone PDFs + new
  `peer_evaluation_midpoint`, announcements, README, Instructor page (competition + quiz sections), Word-syllabus change
  list `_syllabus/2027S/SYLLABUS_DOCX_CHANGES_2026-11-24.md`, iClicker guide `_adm/_brightspace/2027S/ICLICKER_ATTENDANCE_SETUP.md`
  (Purdue's 2026–27 student license unconfirmed — tracker #16), planning docs (subagent). Site rendered and pushed (`f12f27a`).
- **Brightspace (brightspace-build):** plan + generated specs only (Davi: "plan only for now");
  `_adm/_brightspace/2027S/BRIGHTSPACE_BUILD_PLAN_2027S.md`.
- **Videos (video-pilot):** voice-only drafts for nb00 and nb08 (overviews + Colab walkthroughs), ≈ \$2.81 of voice
  credits; HeyGen waits on Davi's review — tracker #17 (HeyGen renews and the ElevenLabs key expires ~Dec 14).
- **Git:** the project's auto-commit Stop hook fired on every session stop and pushed intermediate states ("chore:
  Auto-commit", d31d45d …); no solution leaked (checked). A 4th pre-commit check now refuses any staged
  `*_student.ipynb` containing `INSTRUCTOR SOLUTION` (`.git/hooks/pre-commit` + copy of record). Whether to pause the
  hook during parallel work is Davi's call.
- **Tracker:** comments on #1–#5, #8–#11, #13; #10 re-titled and re-dated (2027-03-02); new #16 (iClicker license),
  #17 (videos before Dec 14), #18 (confirm the defaults), #19 (Colab Run all).
- **Midterm banks (rollout-core subagent, late 2026-11-24):** all 14 forms of `_midterm_exam/2026F/` brought to
  Amendment 1/2 for the Fri Feb 12, 2027 sitting. Slot 13 now gives the five per-fold gains, the `compare_paired`
  interval and the declared margin, and is keyed by the four outcomes. Slot 12 is keyed to fold mean ± SD, with no
  per-model interval. Slot 14 (7 forms re-keyed): the grid winner is a nominee that faces the default. Main recomputed
  all 14 slot-13 intervals independently (all match) and re-ran the gates: item_lint 0 FAIL, validate_banks 0
  failures, check_exam_structure and check_pdfs PASS, answer length PASS on 14 + 3 practice CSVs, option cues PASS.
  Open for Davi: slot 4 on NeuroLogic, NovaCure and TelcoBoost still keys "compare on the validation set"; a blind
  solve of slots 12–15 before printing (Codex was unavailable). Full list:
  `_midterm_exam/2026F/_rewrite/2027S_REVISION_2026-11-24.md`.
- **Instructor repo synced** (`c971511` in the private companion): 20 notebooks, 23 Brightspace pages, 21 guides,
  142 quiz CSVs, 14 midterm cases.

## 2026-11-30 — Friday Written Check-ins and the week-1 survey

All files are in the gitignored `_adm/` folders; nothing in the public course site changed.

- **Check-in booklets (FW1–FW4)** revised against published multiple-choice item-writing guidelines: one clearly best answer, balanced option lengths, no absolute words. `build_fw_sheets.py` enforces the rules, and every booklet still fits two pages.
- **`draft_fw_feedback.py`** drafts each student's 3–5 feedback lines from the results file and an editable catalog. No AI reads student answers.
- **Students Profile Survey:** it now ends with two short, ungraded puzzles about numbers and reasoning, about fifteen minutes in all. The class results help plan the first weeks.

## 2026-11-30 — Full review of all 18 notebooks + verified scientific references (rollout-core session)

Davi asked whether the entire notebook material had been reviewed, updated and tested, and to add the necessary scientific references. It had not been reviewed end to end. Six reviewers (one per notebook group) executed both copies of every notebook headless, read every cell against its output, fixed \~125 wrong statements, numbers or code instructor-first (plus rule, clarity and nb00–nb07 narrative-polish fixes), re-executed (0 errors), and synced video guides, Brightspace pages and quiz banks. An independent Codex read (gpt-6.1-sol, ultra, read-only) supplied reference lists and \~30 suspect statements, each verified by the owning reviewer. New verified library of record `_project_docs/REFERENCES.md` (150 entries, Crossref/JMLR/PMLR/OpenAlex-checked); every Bibliography rebuilt from it (scientific references vs software resources) with \~210 inline author–year citations; course decisions are never attributed to papers. `NOTEBOOK_TEMPLATE.md` §7 updated. Census "tracts" → "block groups" course-wide. Central check: derivation, gates, audit_cv_first PASS × 18; 62/62 quiz banks PASS; 21 guides voice-clean. Not done: git commit, quarto render, instructor-repo sync, Colab "Run all". Summary, decisions for Davi and ranked improvement ideas: `_adm/2027S_review_2026-11-30/REVIEW_SUMMARY.md`.

## 2026-12-01 — Pass 3: approved improvements, edge-case rules and judgment-call rationale (rollout-core session)

Davi approved every recommendation from the 2026-11-30 review and asked for the rationale behind every judgment call, in the voice of undergraduate business students. Course rules: doctrine **Amendment 3** (E1 labelled fold-SD bands on tuning curves; E2 removals keep what you run unless the reduced model wins or is practically equivalent and saves a stated cost; E3 temporal comparisons with a margin band and a written switching rule; E4 the `> **A judgment call here:**` block), **Decision 20**, CLAUDE.md (narrative element 6, display precision 3 in nb00–nb03 / 4 from nb04, `REFERENCES.md`), NOTEBOOK_TEMPLATE (judgment-call block, canonical submission cell). New **Spring 2027 poster rubric** (`_final_project/2027S/rubric/`, criteria 5–6 rewritten to the doctrine). M01/M03 Bank Churn sentence → the Spring rule; PDFs rebuilt. Notebooks: 35 judgment-call blocks across all 18; nb01 splits first and explores training rows only; nb02 coordinate-collinearity demo; nb03 above-cap count; nb04 residual table; nb05 "transform, then expand" (val R² 0.725 vs 0.617); nb06 priced-threshold exercise and coefficient bootstrap; nb07 malignant-positive PR curve and 0.557 as a declared operating point (same cut for every cost ratio 2:1–100:1); nb08 Brier check; nb09 `manager_id` noise check and Exercise 2 finished with `compare_paired` (unresolved); nb11 spread labels; nb12 spatial CV (0.641 vs 0.804) and the removal rule; nb13 leakage demo (R² 0.790 → 0.899, wins the paired comparison, CV cannot flag it); nb14 guardrail/deployment-bar/margin-sensitive judgment calls; nb16 written switching rules + Diebold–Mariano "going further"; nb18 margin band, switching rule (**the worked example now keeps the random-walk benchmark**: EWMA +0.007 < 0.01), luck cell, `make_practice_file()`; nb19 seed, Adam cell, Gemini endpoint, `raise_for_status()`; nb17 rubric checklist, dot strip, captions. Canonical submission cell everywhere; Brightspace pages, guides, quizzes (62/62 parity PASS; masters consistent) synced. Final central check clean; committed, rendered and pushed on 2026-12-01; instructor repo synced. Not done: Colab "Run all" (nb19's torch/transformers cells could not run locally), video re-recording for changed sections, nb17 figure credits (Davi), the two nb14 guardrail tolerances (open).

## 2026-12-01 (evening) — nb00 reframed around understanding, judgment and taste

At Davi's request, nb00 now opens the course with what it trains and how students are assessed, in general terms (no dates). New §1.2 "What This Course Trains: Understanding, Judgment and Taste" (Gemini drafts the code; understanding, judgment and taste stay the student's; why some checks are tool-free), with citations to Rozenblit & Keil (2002), Bastani et al. (2025), Agrawal, Gans & Goldfarb (2019) and Kahneman & Klein (2009), all verified on Crossref and added to `_project_docs/REFERENCES.md`. §2 rebuilt as "How the Course Works: Components and Logistics": a components table (attendance; participation incl. notebook exercises and the written check-ins; quizzes; the midterm; group final project and poster; group S&P 500 competition; group Poster-to-Product; peer evaluation), each component's weight pointed to the syllabus; a short description of the written check-ins (by hand, no devices, completion-graded). Learning objectives, highlights, weekly rhythm and wrap-up updated. Instructor copy first, student derived; both copies run with 0 errors; gates and audit PASS. Video guide nb00 re-indexed (Option B now three videos ≤ 5 min) and Brightspace page 00 updated. The check-ins' syllabus wording is still a draft for the Word syllabus (`_adm/_friday_handwritten/2027S/student_facing/syllabus_and_announcement_text.md`).

## 2026-12-01 (evening) — Brightspace notebook pages rebuilt and created in the merged Spring 2027 course

Davi asked for new Brightspace pages for every notebook, built from the updated notebooks with every component of the Fall 2026 pages, video placeholders for the videos he will produce, the course voice for undergraduate business students, and nothing tied to a date or an edition. Spec and gate: `_adm/2027S_pages_2026-12-01/PAGE_SPEC.md`, `check_pages.py` (components in order, 2027S Colab link, placeholder syntax, no dates/weekdays/terms/weights, no third-person "students", escapes). The six notebook reviewers rebuilt all 18 pages in `brightspace/` (gitignored) — each keeps the Fall page's number of Video sections, adds an overview video, and splits each section into notebook parts of five minutes or less (249 video slots) — and aligned every video guide's production plan with its page. `build_html.py` → Brightspace HTML with visible "Video coming soon" slots. In Brightspace, at Davi's instruction, the two Spring 2027 QM 47400 sections were merged with 001 as parent ("Spring 2027 QM 47400 Davi Moreira - Merge", org unit 1775386), and Modules 0–4 with the 18 pages (teaching order; Module 4: NB16, NB18, NB19, NB17) were created through Brightspace's content API — **all hidden** from students. nb00's wrap-up now matches nb01's split-first order. Not done: videos (slots only), other course components (Start Here, Final Project, competition, Poster-to-Product, quizzes, assignments).

## 2026-12-08 — nb19 prose brought in line with its executed output (video-pilot session)

The nb19 video work found three reading cells that claimed more than the run prints. Davi chose to teach the mislabel rather than swap a review. The instructor notebook was edited first, and the student copy differs in exactly these three cells:

- **Cell 39 (Q&A):** five SGD epochs end at about 64% (64.1% in the run; the official PyTorch Quickstart records 65.0%), not 65–70%.
- **Cell 75 (sentiment):** DistilBERT labels the clearly happy review NEGATIVE at 99% and the mixed review POSITIVE at 100%. The cell now teaches "a confident score is not a correct one", so read a sample of labels before acting.
- **Cell 78 (zero-shot routing):** three tickets are routed right and the password ticket is a defensible call. The pricing question goes to Billing (0.43), with Sales third (0.21). The cell now says so and asks for a check-a-sample step.

The video guide was updated. The voice check is clean and the CV-first audit passes. Video part 02c gets one re-voiced line and a new avatar render; 04c and 04d keep their narration, and only their screens are redrawn. The nb19 Brightspace page needed no change: nb17 really does come after nb19 in Spring 2027.

## 2026-12-13 — Concept animations: nb01 and nb08 pilot (video-pilot session)

Davi dropped the Gemini Notebook (Topic AI) videos on 2026-12-08 and asked for creative, animated concept videos made by
Claude Fable 5.2, piloted on nb01 and nb08, in three versions (his ElevenLabs voice, a free local voice, no narration).

- The 53 Topic AI slots were removed from all 18 Brightspace page sources (gitignored), and `check_pages.py` now rejects a
  leftover one. The nine Gemini files stay in the course `videos/` folder, unlinked.
- The harness lives in `_adm/_videos_2027S/concept_animations/`: a time-driven HTML/SVG kit rendered frame by frame in
  headless Chrome, a script checker (course video rules + CV doctrine wording), a local Chatterbox voice cloned from the
  ElevenLabs narration, and a Whisper check.
- Six Fable agents wrote and animated 18 concepts (nb01 11, nb08 7). Every script was fact-checked against the executed
  notebooks (`FACTCHECK.md`). One line was reworded after the check because "one fifty thousand dollar miss" was heard as
  \$150,000.
- Each animation sits directly above the notebook part that teaches the same idea. Both pages were rebuilt with every slot
  embedded. Nothing has been uploaded to Brightspace yet.
- A course-wide budget is in `BUDGET.md`: about \$4.68 of Fable per animation at API rates, and about 110 animations left.
  The ElevenLabs Pro plan and the Ultra plan cover it at no extra cash, paced by the weekly Fable allowance. The avatar
  version needs one HeyGen month.

## 2026-12-13 — Concept videos: avatar, captions, speed, and the first notebook links (video-pilot session)

Davi asked for concept videos for every notebook after nb00: planned and made by Fable in one session per notebook, in his
ElevenLabs voice, with closed captions and a speed control, his HeyGen avatar composited bottom right on a green screen,
and linked from the notebooks.

- **Sessions:** nb02–nb07, nb09 and nb11–nb13 each have a Fable session that plans its notebook's videos and produces
  them. All ten stopped at the weekly-usage pause (Fable 48% on Dec 13) and resume after the Dec 20 reset. nb14 and
  nb16–nb19 are not started yet.
- **Avatar:** HeyGen renders Davi's avatar on a chroma-key green backdrop from the narration audio, several videos per render
  (`avatar_batch.py`). Each video is cut out of the render by audio cross-correlation, keyed, and overlaid at 31% of the frame
  height in the bottom-right corner. The video keeps its own audio and captions.
- **Hosting and player:** the videos live on a separate public site, `davi-moreira/qm474-concept-videos` (GitHub Pages).
  Each has a player page with captions on by default, a CC toggle, speeds 0.75×–2× (remembered), a transcript and prev/next
  links (`publish_media.py`).
- **Notebook links:** a thumbnail and a one-line link are appended under the matching section heading, inside
  `concept-video` markers, instructor notebook first. No cells are added (`embed_notebooks.py`). nb01 now carries 11 videos
  and nb08 carries 7. The nb08 c04 link sits after the MedScreen results because the video covers both cases.
- **Known gaps:** the nb01 and nb08 pilot animations were made before the avatar corner was reserved, so the avatar covers
  a few corner labels. Every later notebook keeps that corner empty.

## 2026-12-13 (evening) — Concept videos linked in nb02–nb07, nb09 and nb11–nb13 (video-pilot session)

- **Avatar renders:** the 41 videos the notebook sessions finished before the usage pause went to HeyGen in seven
  batches (about 85 minutes of avatar, Standard model). Each batch was composited, checked for sync (audio correlation
  0.81–0.95 at the chosen start), and its contact sheet was looked at.
- **Published and linked:** nb02 (7 videos), nb03 (6), nb04 (6), nb05 (4), nb06 (4), nb07 (4), nb09 (4), nb11 (2),
  nb12 (2) and nb13 (2), plus nb01 (11) and nb08 (7) from earlier: 59 videos on the media site.
- **Embed fix:** when two videos with different anchors fall in the same cell (nb02 c06/c07, nb03 c01/c02), they now
  share one block. Before the fix, the second block replaced the first.
- **Left for after the Dec 20 reset:** the remaining planned concepts in each of those notebooks, and nb14 and
  nb16–nb19 (not started). The same pipeline (`avatar_batch.py`, `publish_media.py`, `embed_notebooks.py`) adds them.

## 2026-12-14 — Concept videos: slower pace, smaller avatar, inline centred in the notebooks (video-pilot session)

Davi reviewed the 59 published concept videos and asked for changes to every video, made and future:
- **Slower pace with pauses between steps** ("as if I was not breathing"; longer is fine, nothing cut). The animation
  renderer now leaves 0.45 s between sentences and 1.6 s between beats (was 0.25 and 0.7). All 59 videos were
  re-rendered from their existing narration (no new voice credits): 113 -> 121 minutes in total (+7%).
- **Smaller avatar** in the bottom-right (25% of the frame height, was 31%). The HeyGen renders were re-timed rather
  than redone: each sentence keeps its own frames, only the silences between sentences are stretched; a
  motion-vs-voice check shows the lip-sync unchanged (42 of 59 videos identical, the rest within a frame or two).
- **Videos play inside the notebooks, centred**, instead of a thumbnail opening a new tab. Colab strips a video's
  caption track and poster, so (Davi's choice) captions are now burned into the picture and the silent first second
  carries a title card. The speed is in the player's own menu; the line under each video links its transcript.
- Media site re-published (277 MB, was 346); notebooks nb01–nb09 and nb11–nb13 re-embedded (changes confined to the
  video blocks; voice grep clean; audit_cv_first PASS). The production brief, the length checker and the shared
  notes tell the notebook sessions to keep these settings for the videos still to come.

## 2026-12-14 (afternoon) — Concept videos resumed: 34 more published, stopped at the weekly usage line (video-pilot session)

Davi asked to resume production "until we achieve 50% of the weekly usage". The ten notebook sessions resumed at
8% (Fable) / 20% (all models) and each started nothing new once either weekly meter passed 40%, leaving room for the
avatar and publishing work; production stopped at Fable 42% / all models 40%. With the avatar work done the meters read
Fable 45% / all models 43%, so two last rounds of two concepts each ran (nb07 c09 + nb12 c06, then nb11 c05 + nb13 c05);
weekly Fable reached 50% as the last one finished, and production stopped for the week.
- **Made today (Dec 14 pacing, burned-in captions):** 34 videos — nb02 c08–c09, nb03 c07–c09, nb04 c07,
  nb05 c05–c08, nb06 c05–c08, nb07 c05–c09, nb09 c05–c09, nb11 c03–c05, nb12 c03–c06, nb13 c03–c05.
- **Avatar:** nine HeyGen batches (r1–r9, about 85 minutes, Avatar 6 Standard at 1080p), each composited and its
  contact sheet checked. HeyGen's UI changed: Delivery now defaults to Avatar 6 Pro (switch to Standard every time),
  and downloads go Review → Continue → Finalize → Download. Chrome allows one automatic download per tab, so each
  batch is downloaded from its own fresh tab.
- **Published:** media site at 93 videos; notebooks re-embedded (voice grep clean; audit_cv_first PASS).
  Complete: nb01 (11), nb02 (9), nb03 (9), nb04 (7), nb05 (8), nb06 (8), nb07 (9), nb08 (7), nb09 (9).
  Partial: nb11 5 of 9, nb12 6 of 9, nb13 5 of 8.
- **Left for after the Dec 20 reset (10 planned):** nb11 c06–c09; nb12 c07–c09; nb13 c06–c08 — plans and
  briefs are in each `concept_animations/nbNN/`. nb14 and nb16–nb19 not started.
- **Listen-checks** (Whisper mismatches judged mishearings, not yet heard by ear) are listed in
  `concept_animations/ORCHESTRATION.md`; the ones worth an ear: nb12 c04 "only the trees that never saw it predict it",
  nb11 c04 "That mix reads 0.468", nb13 c04 "chief financial officer" and "tuned model", nb05 c07 closing line,
  nb07 c09 "the share of cancers caught" (Whisper heard "the sheriff cancer's court").

## 2026-12-20 — Concept videos resumed after the weekly reset: 18 more published, narration stopped at the ElevenLabs cap (video-pilot session)

Davi asked to "resume this task until it concludes" with Fable 5.2 in one session per notebook. The 50% pause was replaced
by a safety stop at 85% of either weekly meter; it was never reached (Fable about 58%, all models about 33% at the end).
Eight notebook sessions ran: nb11, nb12, nb13 (finishing) and nb14, nb16, nb17, nb18, nb19 (new).
- **ElevenLabs key exhausted mid-afternoon** (0 of 400,000 left; nb11 c09 was refused). Every session stopped
  narrating and, as instructed, built and fact-checked the **silent** version of every remaining concept instead. No
  local voice was substituted. Narrating what is left needs about 44,000 credits; the cap raise is Davi's call.
- **Avatar:** five HeyGen batches (r10–r14, about 46 minutes, Avatar 6 Standard). r11–r13 first stayed drafts because
  their tabs closed before HeyGen showed a time estimate; re-submitted. Rule now: keep the tab open until "About N min".
- **Published:** media site at 111 videos (557 MB). Notebooks re-embedded (voice grep clean; audit_cv_first PASS).
  Complete now: nb01–nb09 and **nb12 (9)**. Partial: nb11 8 of 9, nb13 7 of 8, nb14 2 of 9, nb16 2 of 9,
  nb17 2 of 12, nb18 2 of 10, nb19 2 of 11.
- **Ready to narrate (silent build checked):** nb11 c09; nb13 c08 (partly narrated); nb14 c03–c09; nb16 c03–c09;
  nb17 c03–c04 (partly) and c05–c12; nb18 c03–c10; nb19 c03–c11. Each session resumes from its `STATUS.md`.
- **Notebook wording seen in passing (not changed):** nb16 §10 md cell 44 says "Both conditions fail, at every
  margin", but at the small margin Drift's 0.097 clears condition 1; nb13's §5 heading vs its printed "practically
  equivalent" (from Dec 14).
- **Listen-checks** added to `concept_animations/ORCHESTRATION.md` (nb11 c06–c08 "MedScreen", nb14 c02 "the strip",
  nb16 c01–c02, nb17 c01, nb19 c01–c02).
- **Watch:** the media repo is about 880 MB on GitHub; the published site should end near 0.9 GB, under the 1 GB
  Pages limit.

## 2026-12-20 (evening) — Concept videos complete: 154 videos with Davi's voice and avatar in all 17 notebooks (video-pilot session)

Davi raised the ElevenLabs key cap from 400,000 to 450,000 (done in Chrome at his request; the plan had room, so no charge)
and asked to "continue with Fable until it finishes", waiting for the Dec 27 reset only if Fable ran out. It did not.
- **Narration finished** in every notebook. The last nine concepts (nb17 c09–c12, nb18 c09–c10, nb19 c09–c11) were
  narrated by fresh narration-only Fable agents, one at a time (about half the tokens of resuming a maker). nb14 and nb16
  were finished earlier in the evening by their Opus orchestrators. Every final passed `check_concept`, with the avatar
  corner clear. Weekly usage at the end: Fable 89%, all models 54%.
- **Avatar:** ten HeyGen batches (r15–r24, Avatar 6 Standard). All composited with clip lag 0, and every contact sheet was checked.
  r20 first stayed a draft (console: "The draft is being updated. Reload before trying again."); reloading the
  project and generating again fixed it.
- **Published:** media site `davi-moreira/qm474-concept-videos` at **154 videos, 799 MB** (under the 1 GB Pages limit).
  Notebooks embedded (voice grep clean; `audit_cv_first` PASS). Complete: **nb01–nb09, nb11–nb14, nb16–nb19** (nb00 not
  planned). Per notebook: 11, 9, 9, 7, 8, 8, 9, 7, 9 · 9, 9, 8, 9 · 9, 12, 10, 11.
- **Listen-checks for Davi** (transcriber mismatches, none heard by ear yet; full list in
  `_adm/_videos_2027S/concept_animations/ORCHESTRATION.md` and each `nbNN/STATUS.md`). The most likely real slips:
  nb19 c10 at 2:01 "zero-shot" (heard "Zerum shot" even alone); nb17 c11 "text styles", "axis", "gain"; nb17 c12 "link";
  nb18 c04 1:28 "share", c05 0:58 "gain", c10 0:31 "scorers apply"; nb19 c09 0:47 "add a risk"; nb13 c04 "chief
  financial officer". A single-sentence redo needs its entry in `out/_ttscache/` cleared first (otherwise the old take
  comes back at 0 credits).
- **Script notes (not changed):** nb17 c09 paraphrases the margin rule; nb17 c10 shows about 5 s of empty placeholder
  slots; nb17 c11's bad-caption example says "ROC-AUC" over an R² chart (it is the notebook's own example); nb17 c10 has
  a card edge that grazes the avatar corner for 0.4 s at 1:46.
- **2026-12-21:** Davi listened to the flagged lines (nb17 c11–c12, nb18 c04, c05, c10, nb19 c09–c10) and judged all of them good. No re-narration needed; the concept-video work is closed.

## 2026-12-21 — Spring 2027 setup questions answered (tracker #1 closed)

Davi answered the open setup questions; applied in 490d48a and rendered in 858f1ba.
- Announcements are signed "All the best, / Prof. Moreira".
- M05 (conference application) is graded on 100 points with a rubric on the title and abstract. A revision emailed by the end of class Fri Mar 5 can raise the grade by up to 20% (never lowers it), as in Fall.
- Round 02 meetings with Professor Moreira run Mon Mar 29 – Fri Apr 2.
- The P2P kickoff Fri Apr 16 meets online, as in Fall (the third virtual day, after Mar 10 and Mar 12).
- Honors: H1 is due Sun Jan 24 with a check-in the week of Jan 25, so students can file the JMHC scholarly-project proposal by Mon Feb 1.
- P2P professional review panel runs as in Fall (Tue Apr 27 – Fri Apr 30). The Launch Award drops to 3 percentage points for the top three teams per section. Davi wants extra credit kept conservative from now on.
- Groups open the test set at M08.
- A rule for the course-material-issues extra credit (report within 7 days, 1% cap, no credit after Fri Apr 23) is proposed on tracker #4 and waits for Davi's OK before it goes into the Word syllabus.
- **2026-12-21 (later):** Davi approved the issues extra-credit rule and asked Claude to update the Word syllabus. The docx (`_syllabus/2027S/`, gitignored) is now the Spring 2027 syllabus: every item of the change list plus the new rule; the Oct 27 file is backed up in `_backup/`. Three highlighted placeholders remain (office hours, Kaggle link, honors request-form deadline). The issues extra-credit Brightspace claim is now due Fri Apr 30 (reports count until Apr 23).
- **2026-12-21 (later):** Course-evaluation extra credit set to 0.25% per evaluation (mid-term and final), 0.5% in total (Davi). It is in the Word syllabus and the Brightspace drafts (`ec-values` resolved); the issues extra-credit draft PDF now carries the approved rule.
- **2026-12-21 (evening): course setup push.** Davi confirmed every Nov 24 rollout default as built (#18). Closed #2 (Spring poster rubric revised: Amendment 2, compare_paired, test set at M08), #3, #5 (Spring Instructor tab, encrypted, mirror synced), #6 (class search: Section 001 MWF 10:30–11:20, Section 002 MWF 9:30–10:20, WTHR 114, swapped from Fall), #12 (honors request form closes Mon Jan 25, 2027), #17 and #18. The TA request (to Amy Kingma) and the iClicker questions (to Innovative Learning) are in Davi's Outlook Drafts, unsent (#7, #16).

---

## 2026-12-22 — Spring 2027 weights, attendance rule and Brightspace build

- **Decision 21 (Davi):** Attendance 3 (all or nothing at 85%), Participation 5, Quizzes 7, Midterm 20, Course Case Competition 15, Final Project 35, Poster-to-Product 15. Attendance corrections by email before class or the same day; extra credit as a share of the final grade (evaluations 0.25% each, issues 0.1% each up to 1%). Syllabus, README, plan, competition and P2P materials updated.
- **Brightspace:** gradebook, empty project groups, 47 assignments with PDFs, 18 quizzes and the content modules built in the Spring shell. Everything is hidden and the course is inactive.
- **Dates:** the Brightspace course start stays Jan 6 (Davi); first class Mon Jan 11, per Purdue's academic calendar.
- **Next:** items waiting on inputs are listed on tracker issue #8.

## 2026-12-22 (later) — three competitions, class as a lab, new DSB grading policy (Decision 22)

- **Competitions (Davi):** three Kaggle team competitions at 5% each: Regression (Jan 25 – Feb 19), Classification (Feb 15 – Mar 5), S&P 500 Forecast (Mar 3 – Mar 26, live window Mar 29 – Apr 23). One final submission each. Rank points fall in equal steps from first (all) to last (half). Packages in `_course_case_competition/2027S/`; private host files stay out of this repository. Not created on Kaggle yet.
- **Class as a lab (Davi):** videos and quiz before class (quiz due 11:59 PM the night before); class is a quick walk-through, questions and team time. Calendar script, schedule, syllabus, notebooks and Brightspace pages updated.
- **Grading policy:** the syllabus follows the Daniels School policy on Undergraduate Grading (20-3, effective January 1, 2027). Website and Word syllabus agree, including the schedule table inside the Word file.
- **Surveys:** profile, midterm feedback, reflection and the two peer evaluations are Qualtrics forms, linked from their Brightspace assignments. The peer-evaluation method is written in the Peer Evaluation 2 PDF.
- **Brightspace:** 55 of 58 assignments, all 19 quizzes, the Poster-to-Product stage pages, a schedule page and a TA/office-hours page with placeholders. Everything is hidden and the course is inactive.
- **Checks:** CV-first audit PASS, voice checks clean, milestone sources match the calendar, Brightspace read-back matches the specs.
- **Later, on the tracker:** Kaggle setup (#10), Poster-to-Product Round 03 (#20) and overview (#21), DataCamp (#22), links still to create (#24), TA team (#7).

---

## 2026-12-22 — Colab run-all of all 18 student notebooks (tracker #19)

- **Result:** 18/18 published notebooks ran top to bottom on free Colab with 0 errors. Times per notebook, and how each was run, are in `notebooks/COMPLETION_STATUS.md`. nb14, nb16, nb17 and nb18 were run with nbclient on a Colab machine; the other 14 with Run all from the GitHub link.
- **nb12 and nb13 made faster** (31 → 19 minutes and 13 → 9 minutes) with the same folds, grids and printed scores (`warm_start` forests, `staged_*` scoring, fits reused between sections). Cell 2 of each asks for Run all on opening, and Exercise 2 states its computing time (about 6 and 4 minutes).
- **nb19** ran in full for the first time (FashionMNIST and the local language models); outputs match the text. The hosted-LLM cell skipped itself (no key set), so the paid-API path is untested.
- **Last digits:** tree, forest and boosting scores differ between machines in the third or fourth decimal; the printed verdicts do not. nb12–nb14 now say so.
- **Left:** nb18's code is being revised for the three competitions; run the new version in Colab after it is published.

- **2026-12-22 (evening), tracker #19 closed:** with the three-competition update published (c704cf8, 8d7d721), the new nb18 and the Competition 1 and 2 starter notebooks ran in Colab with 0 errors (20 s, 13 s, about 20 s). Davi decided to keep nb12 at 19 minutes.

---

## 2026-12-25 — Competition 1 becomes individual (Decision 23)

- **Decision 23 (Davi):** Course Case Competition 1 (Regression) is individual: rank 70, notebook 30 (clean 12, evidence 12, decision 6), no peer evaluation, private leaderboard codes (`QM474-NNN`). Competitions 2 and 3 stay team competitions with the same grading. Dates and weights do not change.
- **Dates:** Sun Jan 31 is now the day each student has joined Kaggle; the Kaggle team setup moves to Sun Feb 21, for Competition 2.
- **Groups:** provisional until Mon Jan 25, final with the Group Contract (Sun Feb 7); the syllabus says what happens when a teammate leaves.
- **Updated:** calendar script and its outputs, website and Word syllabus, README, the three competition instructions, the Competition 1 starter notebook, Final Project overview, Milestone 00 and Peer Evaluation 2 PDFs, nb00, nb05 and nb18 (one or two sentences each), announcements drafts, CLAUDE.md.

---

## 2026-12-25 (evening) — Competition 1 asks only for what class has presented (Decision 23, item 9)

- **Rule (Davi):** students are not required to do anything that class has not had the chance to present.
- **Competition 1 starter notebook:** now in two steps. Step 1, from Jan 25, checks models on a validation split (nb03 to nb05). Step 2, from Feb 8, repeats the comparison on five folds with `compare_paired` (nb08); its supplied cell says so. The grading does not change.
- **Instructions:** "Everything graded is presented in class by Wednesday, February 10." Trees, random forests and boosting are marked optional. The log-of-the-target tool left the starter (Davi): no class presents it. The experiment log has an example in the starter and is shown in class on Jan 25.
- **Competition 3 instructions:** the peer evaluation covers Competitions 2 and 3, not all three (one sentence missed earlier today).
- **Checks:** instructor and student copies of the starter ran top to bottom; the grading script passes its self-test. Competition 2 needs nothing taught after it opens in class. Competition 3 had one item that nb18 names but does not compute, the range of the weekly backtest scores; Davi dropped it from the instructions and from nb18.

---

## 2026-12-25 (night) — 27 videos redone after the competition and quiz changes

- **Why:** the recordings still described three team competitions, a separate "memo" in nb18, and a quiz due after class. Davi approved the redo ("Record all six", then "Fix all 21").
- **Brightspace (course still hidden):** 25 clips and their captions replaced under the same names in `videos/`: the three setup videos of nb00, the project clip of nb05, six clips of nb18, and the closing clip of 15 notebooks. Lengths changed by a few seconds at most; no page or guide states a length.
- **Public video site:** concept videos 6 and 10 of nb18 replaced; they now say "notebook" and "champion statement". Video 10 is 2:39 (was 2:40).
- **Checks, every clip:** the speech was transcribed and compared with the captions, lip sync measured at five points, frames viewed, and each file read back from Brightspace and matched by hash.
- **Follows separately (Brightspace session):** the temporary notes that translated "memo", on the NB18 page and under concept videos 6 and 10 in nb18, come out now that the videos say it right.

---

## 2026-12-26 — nb18: the two "memo" notes come out

- **Why:** concept videos 6 and 10 were re-recorded on 2026-12-25 and now say "notebook" and "champion statement", so the notes that translated "memo" under them are no longer needed. Davi approved publishing.
- **Change:** text cells 16 and 31 of the student notebook (instructor copy first): both notes removed, and the length of video 10 corrected to 2:39. No code cell changed.
- **Checks:** both live videos and their captions read back without "memo"; the student copy equals the instructor copy minus solutions; the voice check and the CV-first audit pass.
