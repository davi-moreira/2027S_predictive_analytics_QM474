# Notebook Creation Status

**Spring 2027 edition — status as of the 2026-11-24 rollout; Colab run-all done 2026-12-22.** Session reports: `_adm/2027S_setup_2026-11-24/reports/` (rollout-early, rollout-core, rollout-trees, sp500-competition).

## Rebuilt / updated 2026-11-24 (18/18 Spring notebooks)
✅ Instructor copy edited first, student copy derived; executed headless (seed 474, scikit-learn 1.6.1), 0 errors; gates clean

| NB | 2026-11-24 change | Headless run | Gates | Colab "Run all" |
|---|---|---|---|---|
| nb00 Launchpad | Updated — course map (one champion per case, criteria stated before scoring), group S&P 500 competition, arc in teaching order nb16 → nb18 → nb19 → nb17 | ✅ | ✅ | ✅ under 20 s |
| nb01 EDA & Splits | Updated — workflow preview (incumbent, criteria block, ladder); leakage demo no longer scores `y_test` | ✅ | ✅ | ✅ 24 s |
| nb02 Preprocessing Pipelines | Updated — Exercise 2 is a provisional single-split comparison against a declared gap | ✅ | ✅ | ✅ 19 s |
| nb03 Regression Metrics & Baselines | Updated — template records incumbent, decision margins, provisional status | ✅ | ✅ | ✅ 15 s |
| nb04 Linear Features & Diagnostics | Updated — "validation leader", not winner | ✅ | ✅ | ✅ 15 s |
| nb05 Regularization | Updated — a tuning maximum is a nominee; competition section → S&P 500 | ✅ | ✅ | ✅ 1 min 16 s |
| nb06 Logistic Regression & Pipelines | Updated — `LogisticRegression(C=1)` named incumbent; FP/FN labels and numbers re-derived | ✅ | ✅ | ✅ 21 s |
| nb07 Classification Metrics | Updated — new Section 6 (Brier score + reliability curve); MedScreen decision rules | ✅ | ✅ | ✅ 18 s |
| nb08 Cross-Validation | Rebuilt — `compare_paired` and the four outcomes; ends on one 80/20 split + five folds | ✅ | ✅ | ✅ 19 s |
| nb09 Tuning + FE + Leakage | Rebuilt — a search's best cell is a nominee that faces the default; one 80/20 split | ✅ | ✅ | ✅ 30 s |
| nb11 Decision Trees | Rebuilt — readability caps, one-SE nominee, `compare_paired` | ✅ | ✅ | ✅ 34 s |
| nb12 Random Forests | Rebuilt — nominee vs default forest; importance inside the 5-fold loop; champion ladder | ✅ | ✅ | ✅ 19 min |
| nb13 Gradient Boosting | Rebuilt — instructor order repaired; nominee vs default GBM; four-step ladder | ✅ | ✅ | ✅ 9 min |
| nb14 Model Selection Protocol | Rebuilt — criteria block → `champion_ladder` → frozen champion → one ceremony per case | ✅ | ✅ | ✅ 2 min 16 s † |
| nb16 Time-Series Forecasting | Rebuilt — walk-forward origins, Seasonal-Naive incumbent, S&P 500 Part B | ✅ | ✅ | ✅ 52 s † |
| nb17 Data Communication & Poster | Updated — §14 paired-gain chart + champion statement | ✅ | ✅ | ✅ 3 s † |
| nb18 Competition Workflow | Replaced — S&P 500 group forecasting competition workflow | ✅ | ✅ | ✅ 20 s |
| nb19 Deep Learning | Updated — MLP vs the nb14 champions with `compare_paired`; Exercise 1 → S&P 500 competition | ⚠️ partial (full run on Colab) | ✅ | ✅ 6 min |

**Gates run:** voice grep on every student copy (only sanctioned matches remain: "Student's t" in nb08, nb09 and nb18, and the CCO URL path `…/Students/…` in nb17); no `INSTRUCTOR SOLUTION` in any student copy; JSON valid, student = instructor minus solution cells; `scripts/audit_cv_first.py` prints `RESULT: PASS` (test-set lock: only nb14 cells 30 + 34; data roles clean, nb16 and nb18 exempt); `scripts/voice_check_guides.py` clean on the changed guides; `scripts/audit_answer_length.py` PASS on every changed quiz bank.

## Colab run-all (2026-12-22, free Colab, 2 processors)
✅ **18/18 notebooks ran top to bottom with 0 errors.** Times include connecting to Colab, except those marked †.
- † Run on a Colab machine with nbclient instead of clicking Run all (Colab limits how often a session can be restarted). Same code, same machine type; the time covers only the cells.
- nb18 was run again after the three-competition version was published (8d7d721): 12/12 code cells, 0 errors, and the numbers match the text.
- **Competition starters** (Run all from GitHub): `c1_regression_starter_student.ipynb` 6/6 code cells, 13 s; `c2_classification_starter_student.ipynb` 7/7 code cells, about 20 s. 0 errors and no warnings; in both, the saved file equals `sample_submission.csv`.
- **nb12 and nb13 were too slow** (31 and 13 minutes), so their code was made faster on 2026-12-22 without touching the folds, the grids or any printed score: forests grow tree by tree with `warm_start`, boosted models are scored with `staged_*`, and later sections reuse fits. Now 19 min and 9 min. Cell 2 of each tells you to click Run all as soon as you open it.
- **nb19:** the FashionMNIST and LLM cells ran for the first time: 64.1% test accuracy after five SGD passes (the figure the text quotes), 83.5% after one Adam pass, and the sentiment and ticket-routing outputs match the text. The hosted-LLM cell skipped itself because no key is set, so the paid-API path is **not tested**.
- Tree, forest and boosting scores can differ from the text in the third or fourth decimal, because ties between equally good splits are broken differently on each machine. Every printed verdict was the same on Colab and on the Mac. nb12, nb13 and nb14 say so in cell 2.
- The second exercises are heavy too: the solution code computes for 6 min 10 s in nb12 and 4 min 3 s in nb13 on Colab. Each exercise now says so.

## Retired (not in the Spring 2027 arc)
nb10 (midterm casebook), nb15 (M03 walkthrough), nb20 (course wrap). The nb15 and nb20 files remain in `notebooks/` as Fall 2026 versions; they were not rebuilt.

## Target
🎯 18/18 Spring 2027 notebooks Colab-verified before release (met 2026-12-22). If a notebook's code changes after that, run it in Colab again.
