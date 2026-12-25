# Course Case Competition 3: S&P 500 Forecast. Reference (Spring 2027)

**Course:** QM47400 Predictive Analytics · **Term:** Spring 2027 (sections 001 and 002, one shared competition)
**Instructor:** Professor Davi Moreira
**Kaggle title:** Spring 2027 QM47400 Case Competition 3: S&P 500 Forecast
**Weight:** 5% of the course grade. It is the last of three competitions, 5% each (1 Regression, 2 Classification, 3 S&P 500 Forecast).
**100 points:** rank 40 · method notebook 40 · peer evaluation 20.

> **This file is the canonical reference for Competition 3.** The syllabus, the schedule
> (`scripts/build_2027S_calendar.py`), the Brightspace text, nb16, nb18 and the student instructions
> (`course_case_competition_instructions.md`) must agree with it. Change this file first.
> Built 2026-11-24; revised 2026-12-22 for the three-competition rules (Decision 22).

---

## 1. Decision record

- **2026-11-24 (Davi):** the competition switches from bank churn (Kaggle classification) to a **group
  forecasting competition on the S&P 500 with current data**, run with/after the time-series topic, with
  a new nb18. Teams = final-project groups, Kaggle team name `Group NN`. Calendar: nb16 Mon Mar 1,
  nb18 Wed Mar 3 (kickoff), nb19 Mon Mar 8, Wed Mar 10 and Fri Mar 12 virtual work sessions.
- **The design (2026-11-24, unchanged):** quantile forecasts of the cumulative log return at
  five horizons; scaled pinball loss; random-walk benchmark; an **ungraded Kaggle practice round** on
  past Thursdays; a **host-scored live round** (Kaggle cannot rescore a community competition after
  the solution is known, §5).
- **2026-12-22 (Davi, Decision 22):** three competitions instead of one, 5% of the course grade each, one final
  submission per competition, and a stricter grade by position in the ranking. For Competition 3: rank 40 +
  notebook 40 + peer evaluation 20; the forecast memo became a short **champion statement** inside the notebook;
  the Brightspace submission has two files; the Kaggle team name `Group NN` is the same as in Competition 2.
  This settles the old open item on the rank weight: 40 points by the shared formula (§7).

## 2. Calendar (all times Eastern)

| Date | Event | Notes |
|---|---|---|
| Sat Feb 27 – Tue Mar 2 | Launch build of the practice files (§8) | Needs the close of Fri Feb 26 |
| Wed Mar 3 | Kickoff (nb18); Kaggle practice round opens | Davi launches the practice competition before class. Teams join and form the same `Group NN` team again: Kaggle does not carry teams over from one competition to the next. (Teams start in Competition 2, with setup due Sun Feb 21; Competition 1 is individual, Decision 23.) |
| Wed Mar 10, Fri Mar 12 | Virtual work sessions | Competition + final project |
| Mar 15–20 | Spring break | |
| Thu Mar 25, 11:59 PM | Practice round closes; team merges close too | 2027-03-26 03:59 UTC (EDT is UTC−4) |
| Thu Mar 25, close | **Live origin** $T$ | Last information a forecast may use |
| Fri Mar 26, 11:59 PM | **Live forecast and method notebook due (Brightspace, one submission, two files)** | NYSE closed (Good Friday), verified |
| Mon Mar 29 – Fri Apr 23 | Live window, 20 trading days | No NYSE holiday inside (verified) |
| Sat Apr 24 – Sun Apr 25 | Host scores the live round (§8) | Yahoo has Friday's close the same evening |
| **Sun Apr 25** | Standings posted on Brightspace | If the data source lags, post Mon Apr 26 |
| Fri Apr 30 | Final peer evaluation | Carries the 20 peer points |

## 3. The task — exact definitions

- **Target:** $y(T,h) = 100\ln(P_{T+h}/P_T)$, $P$ = S&P 500 daily close, $T+h$ = the $h$-th trading day after $T$.
- **Horizons:** $h \in \{1,5,10,15,20\}$. Live: $T$ = Thu 2027-03-25; targets Mon Mar 29, Fri Apr 2, Fri Apr 9,
  Fri Apr 16, Fri Apr 23 (computed by `scripts/build_competition_files.py` from the NYSE 2027 calendar).
- **Forecast:** quantiles q10, q25, q50, q75, q90 per row (non-decreasing, percent).
- **Row id:** `YYYY-MM-DD_hNN` (origin date, horizon), e.g. `2027-03-25_h05`.
- **Score (lower is better):** row loss = mean over the five quantiles of $\max(\tau u, (\tau-1)u)$, $u = y - q_\tau$,
  divided by $s_T\sqrt{h}$; $s_T$ = SD (ddof 1) of the 252 daily log returns in percent ending at the origin close.
  Average rows within an origin, then origins. Code: `scripts/sp500_scoring.py::score` (Kaggle signature,
  `ParticipantVisibleError` messages, self-test: `python scripts/sp500_scoring.py`).
- **Benchmark:** random walk, $q_\tau = z_\tau s_T\sqrt{h}$. **Skill** = 1 − team score / benchmark score.

## 4. Why this design — evidence (A1: every number below was computed)

**One live month is mostly luck.** `scripts/luck_analysis.py` (Yahoo data, 392 Thursday origins
2019-01-03 → 2026-10-01, the competition's exact metric; run 2026-11-24):

| Forecaster | Mean score |
|---|---|
| Random-walk benchmark | 0.2730 |
| EWMA volatility (λ = 0.94) | 0.2634 |
| Drift + EWMA | 0.2603 |
| Overconfident (benchmark at half width) | 0.2869 |
| Point only (all quantiles 0) | 0.3766 |

| Pair (first is better on average unless noted) | P(first wins) — one origin | — 26-origin block (n = 15) |
|---|---|---|
| EWMA vs benchmark | 0.638 | 0.733 |
| Benchmark vs overconfident | **0.492** | 0.667 |
| EWMA vs overconfident | 0.615 | 1.000 |
| Benchmark vs Drift + EWMA (drift better here) | 0.344 | 0.267 |
| Benchmark vs point only | 0.878 | 1.000 |

Reading: a **range** is essential (a point-only forecast loses 88% of single months), but between two
reasonable ranges a single month is close to a coin toss — the benchmark beats a band half as wide in
**49%** of single weeks although it is better on average. A 26-week block (the practice round's size)
separates them much better. nb18's first worked example shows the same thing on one origin
(2026-10-01: overconfident 0.1547 beats the benchmark 0.1724).

**Independent check (Codex, synthetic GARCH(1,1) with Student's t(5) innovations, 60,000 simulated
months; code in `_adm/codex_collab/2026-11-24_sp500-competition-design/run_log.txt`, re-run and
reproduced by Claude 2026-11-24):** with one month, the better of two close methods wins 53–54% of the
time under the interval score; MAE and RMSE **cannot distinguish** a volatility-aware forecast from a naive
one at all (exact ties); a severely overconfident range still wins 35% of months; pooling 12 independent
months raises the volatility-aware method's win rate against overconfidence to 98%. The 20 daily
cumulative returns of one month are so correlated that they are worth about **1.45** independent
observations — so the competition scores 5 horizons, not 20. A score expressed as a ratio to the random
walk on one month ranges from 0.54 to 1.98 (1st–99th percentile) for two near-identical methods — so the
ranking uses the scaled loss, and skill is only reported.

**Re-run 2026-12-22** with current data: both tables above reproduce to the last digit.

**Consequences:** quantiles + pinball loss (not a point metric); five horizons; scale by $s_T\sqrt h$; an
ungraded multi-origin practice round to teach the method; rank carries 40 points here and 70 in Competitions 1 and 2 (§7).

## 5. Kaggle platform facts (verified 2026-11-24; the freeze after launch re-verified 2026-12-22)

| Fact | Source |
|---|---|
| A solution file has a `Usage` column with values Public, Private or Ignored | [Kaggle — Competitions Setup](https://www.kaggle.com/docs/competitions-setup), "Prepare the Dataset" |
| Custom Python metrics are available to community hosts (Host › Evaluation Metric): function of `solution`, `submission`, `row_id_column_name`, all arguments and the return type-annotated, `ParticipantVisibleError` for messages, 30-minute runtime limit, no internet | same page, "Set Up Scoring" / "Creating a New Metric" |
| **"You can upload a new solution file, but you must contact Kaggle Support to trigger a full rescore of an active competition"**; Kaggle "does not provide hands-on support for Community Competitions" | same page, FAQs |
| Via the CLI, re-uploading a solution "only works pre-launch; after launch the solution file is frozen"; rerun scoring "requires Kaggle admin access for now" | [Kaggle CLI — competition_creation.md](https://github.com/Kaggle/kaggle-cli/blob/main/docs/competition_creation.md) |
| A host can designate a submission as a "Benchmark"; set "Score Decimals to Display" | Competitions Setup, "Test Your Competition" / "Finalize & Launch" |
| Visibility: private competitions, invitation URL, optional restricted email list (notebooks disabled by default there) | Competitions Setup, "Visibility & Access" |

**Design consequence:** a live round whose answer key exists only after Apr 23 cannot be scored
self-service on Kaggle. **Kaggle hosts the practice round** (answer key known at launch); **the live round
is scored by the host** with `scripts/score_live_round.py` — the same `score` function — and the
standings are posted on Brightspace. Optional upside: Davi may ask in the Competition Hosting forum or
Kaggle Support whether they would rescore a live competition after a solution upload; the course does not
depend on it.

## 6. Data source and licensing (checked 2026-11-24, again 2026-12-22)

| Source | What its terms say (short quotes) | Course use |
|---|---|---|
| **FRED `SP500`** ([series](https://fred.stlouisfed.org/series/SP500), [legal](https://fred.stlouisfed.org/legal/)) | Series notice: S&P Dow Jones Indices copyright; "Reproduction of S&P 500 in any form is prohibited except with the prior written permission"; tagged "Copyrighted: Pre-Approval Required" (non-commercial educational or personal use only). Legal page, prohibitions that apply to **"all use … including non-commercial, educational, and personal use"**: using FRED content "in connection with the development or training of any software program or system or machine learning". 10 years of daily history only. | **Not used** for modelling (nb16/nb18 do not touch FRED). |
| **Yahoo Finance via `yfinance`** ([terms](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html)) | Content may not be reproduced or distributed; automated collection is restricted without permission; Yahoo displays content it does not own. `yfinance` is an unofficial library, preinstalled in Colab. | **Default student pull** (each student downloads for their own coursework; nothing redistributed). Residual terms risk — see the decision below. |
| **Stooq** | Downloads sit behind a JavaScript bot check (tested 2026-11-24) | Not usable from Colab. |
| **S&P Dow Jones Indices** (owner) | Its terms pages refuse automated reading (403 on 2026-11-24 and again on 2026-12-22): **UNVERIFIED**. FRED lists `index_services@spdji.com` for permission requests. | Permission route. |

**What the course publishes:** forecasts, code and scores only. The builder writes the practice answer key
(derived log returns, hidden from participants) to the gitignored `_adm/_competitions/2027S/c3_sp500/build/`; it is
uploaded **only** to the private Kaggle competition as the hidden solution.

**Second check, 2026-12-22.** No change that alters the design:

- **Yahoo** (terms page reads as updated 11 December 2026, date not confirmed word for word): still no reproduction or
  distribution without written permission, and no automated collection "without our express, prior permission". It has
  no exception for teaching and no clause on machine learning. So the `yfinance` pull is still a residual risk.
- **`yfinance` README:** "the Yahoo! finance API is intended for personal use only"; the tool is "intended for research
  and educational purposes"; rights to the data itself are left to Yahoo's terms.
- **FRED:** still prohibits use for "the development or training of any software program or system or machine learning",
  for all users including educational. Still not used.
- **Nobody's terms that we could read say anything about derived returns** in a hidden answer key.

`[[PENDING sp500-data-license: still open, and only Davi can close it: (a) accept the residual risk (teams pull Yahoo
data for their own coursework; the hidden Kaggle answer key holds derived returns only); or (b) email
index_services@spdji.com for written classroom permission (draft in kaggle_host_setup_guide.md §0), which needs to go
out in January to be answered before the launch build; or (c) ask Purdue Libraries' business librarian for a licensed
daily S&P 500 source usable in class. Also open: S&P's own terms page has to be read by a person in a browser. Until
decided, the materials follow (a).]]`

## 7. Grading (100 competition points = 5% of the course grade)

| Component | Points | Of the course grade | Depends on the market? |
|---|---:|---:|---|
| Rank in the live round | 40 | 2.0% | Yes; the luck spread is 20 points = 1.0% |
| Method notebook, champion statement included | 40 | 2.0% | No |
| Peer evaluation (final, Fri Apr 30, individual) | 20 | 1.0% | No |

**Rank points = 40 × [0.5 + 0.5 × (N − rank) / (N − 1)]**, the formula of all three competitions (70 in Competitions
1 and 2), with N = teams with a valid, on-time file. First place 40, last place 20, equal steps (0.8 with 26 teams).

- Full-precision score; only an exact tie shares the average rank; no adjustment afterwards. Two teams that submit the
  unchanged benchmark, rounded the same way, tie exactly.
- Missing, invalid or late file: 0 and not counted in N. Notebook does not reproduce the file (more than 0.001 on
  any quantile): 0, and the other teams keep their ranks.
- The "no better than the benchmark earns half" rule of Competitions 1 and 2 does **not** apply here.

**Why 40 and not 70.** One live month is mostly luck (§4): between two reasonable ranges the better one wins about
half to two thirds of single months. With 40 points, the whole distance from first to last place is 20 of 100 points,
one point of the course grade. The other half of the group's grade is evidence the team controls.

**Notebook rubric (40).** The student instructions carry the full wording.

| Criterion | Points |
|---|---:|
| Reproducible, no look-ahead | 8 |
| Walk-forward backtest (52 or more weekly Thursday origins, five horizons, same origins for every model) | 8 |
| Honest comparison with the random walk (two challengers, paired gains described, rule written first) | 8 |
| Calibration check (50% and 80% bands at every horizon) | 5 |
| Champion statement (about 200 words, written before the month starts) | 6 |
| Valid practice entry as `Group NN` by Thu Mar 25 | 3 |
| Readable code and AI-use note | 2 |

Grading anchors. *Reproducible:* re-run the notebook with `DATA_END = "2027-03-25"` and compare the regenerated file
with the submitted one (tolerance 0.001 per quantile; Yahoo history can shift by rounding). *Honest comparison:* full marks
require the paired description and a champion rule stated before the backtest. *Champion statement:* an edge the backtest
does not show loses the points even if the live rank is good; the expected score range is graded for being stated and
derived from the backtest, not for being right.

**Deductions (−10 each):** a file not named `NN_c3_live_forecast.csv` / `NN_c3_notebook.ipynb`; Kaggle team name not
`Group NN` when the practice round closes.

## 8. Host procedures

**Launch build of the practice round: Sat Feb 27 to Tue Mar 2, 2027.** The most recent Thursday that can be an origin when
the round opens is **Thu Jan 28, 2027**: its 20th trading day is Fri Feb 26 (the next Thursday, Feb 4, needs Fri Mar 5).
Then follow `kaggle_host_setup_guide.md`:

```bash
~/.venvs/sp500comp/bin/python _course_case_competition/2027S/scripts/build_competition_files.py --last-practice-origin 2027-01-28
```

It builds 26 Thursday origins, 2026-07-30 to 2027-01-28 (Thanksgiving is skipped); the earliest 13 public, the latest 13
private; output in `_adm/_competitions/2027S/c3_sp500/build/` (gitignored). Run too early, it stops and says so. A bar
dated today is dropped until 5 PM New York time: on 2026-12-22 at 10:23 AM Yahoo returned a price in progress as that
day's "close".

Test build 2026-12-22 with the data of that day: origins 2026-05-28 to 2026-11-19, 130 rows, benchmark 0.2687 (public
0.2402, private 0.2972); a perfect file scores 0; nb18's `make_practice_file` with the benchmark scores 0.2687 on it too.

**Live round (Sat Apr 24 or Sun Apr 25):** download the Brightspace submissions into one folder (subfolders are fine), then

```bash
~/.venvs/sp500comp/bin/python _course_case_competition/2027S/scripts/score_live_round.py --submissions <folder> --groups 26
```

Add `--late NN` for files after the deadline and `--not-reproduced NN` after the integrity check. It prints the truth for
the five horizons, validates every file with the Kaggle rules, ranks the valid ones, computes the rank points and each
team's skill against the random walk, and writes `standings.csv` (for grading), `standings_to_post.csv` (group, score,
skill, rank: the one to post) and `per_row_losses.csv` to `_adm/_competitions/2027S/c3_sp500/live_results/`. Do not
post index values.

Rehearsed 2026-12-22 on Thu 2026-11-19 as if it were live, with 26 made-up groups: 22 ranked, first place 40 points and
last 20, two identical files shared rank 3.5, and a late file, crossed quantiles, a wrong origin date, a wrong file name
and a missing file were each handled as the rules say. nb18 run with `DATA_END = "2026-11-19"` wrote the same file as the
independent script. `--self-test` checks the formula, the ties and these cases on simulated prices.

**Integrity check (before posting):** re-run each `NN_c3_notebook.ipynb` with `DATA_END = "2027-03-25"`; confirm the
last close used is 2027-03-25 and the regenerated file matches. Rank points depend on it.

## 9. Risk register

| Risk | Mitigation |
|---|---|
| Yahoo/yfinance blocked or rate-limited in Colab | `load_sp500(csv_path=...)` with a self-downloaded CSV; groups keep their own CSV from an earlier successful pull (never shared). |
| Kaggle cannot score the live round | Designed out: host-scored live round (§5). |
| A team runs the live forecast before the close | nb18's loader stops with a message until 5 PM ET; the instructions say to run it after 5 PM on Thu Mar 25. |
| Kaggle deadline time zone | Thu Mar 25, 11:59 PM EDT = 2027-03-26 03:59 UTC. Saved in the draft and read back 2026-12-22: `03/26/2027 03:59:00 AM UTC`. |
| Unscheduled NYSE closure in the window | Horizons follow trading days; standings move later by the same number of days. |
| Extreme market move | Scaling by $s_T\sqrt h$ is fixed before the window; a crash inflates every team's loss, which leaves ranks meaningful; the distance between first and last place is 20 points. |
| Ties | Average rank, exact ties only. |
| Late live forecast | Not ranked (information advantage): 0 rank points. |
| Data revisions between Mar 26 and Apr 25 | The host scores with the data as downloaded on scoring day; reproduction tolerance 0.001. |
| Group data sharing or uploading index data | Instructions forbid it; graded as an integrity issue. |

## 10. Files in this folder

| File | Purpose |
|---|---|
| `course_case_competition_instructions.md` | Student-facing rules, dates, rubric (source of the PDF) |
| `course_case_competition_instructions.pdf` | What Brightspace attaches; rebuild with `python3 _course_case_competition/2027S/scripts/build_instructions_pdf.py` |
| `course_case_competition_reference.md` | This file |
| `kaggle_host_setup_guide.md` | Step-by-step Kaggle setup for Davi |
| `scripts/sp500_scoring.py` | The metric (Kaggle custom-metric code), benchmark, helpers, self-test |
| `scripts/build_competition_files.py` | Practice answer key, sample submission, origins list, live template/calendar |
| `scripts/score_live_round.py` | Host scoring of the live round, rank points, `--self-test` |
| `scripts/build_instructions_pdf.py` | Checks the dates and builds the student PDF |
| `scripts/luck_analysis.py` | The §4 evidence |
| Teaching notebooks | `notebooks/nb16_time_series_forecasting_*.ipynb`, `notebooks/nb18_competition_workflow_*.ipynb` |

## 11. Change log

| Date | Change | Authored by |
|---|---|---|
| 2026-11-24 | Initial Spring 2027 S&P 500 design: quantile/pinball target and metric, practice round on Kaggle, host-scored live round, an earlier point split (replaced 2026-12-22), scripts, verified Kaggle/NYSE/licensing facts. Codex partner run (gpt-6.1-sol, max, read-only) stopped early on credits; its independent design (Kaggle practice + Brightspace-frozen live forecast + published scorer; q10–q90 wide format; small rank weight) and its GARCH simulation were verified and merged. | Davi Moreira (with Claude assistance) |
| 2026-12-22 | Three-competition rules (Decision 22): Competition 3 of three, 5% of the course grade; rank 40 (shared formula) + notebook 40 + peer evaluation 20; memo replaced by a champion statement in the notebook; two files, `NN_c3_live_forecast.csv` and `NN_c3_notebook.ipynb`; no separate team-setup step; one final submission. In-class work table. Scorer: shared rank formula with tests, late and not-reproduced options, Brightspace subfolders. Loaders refuse an unfinished trading day. Launch build pinned to the Jan 28 origin. Data terms checked again. The metric file meets the constraints of Kaggle's current metric template. Private Kaggle draft created, not launched: settings, texts, rules and the validated custom metric are saved; the data files wait for the launch build (host guide). | Davi Moreira (with Claude assistance) |
