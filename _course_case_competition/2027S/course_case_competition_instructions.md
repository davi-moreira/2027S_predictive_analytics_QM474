---
kicker: "Course Case Competition 3"
title: "S&P 500 Forecast"
fontsize: "10pt"
csv: ["Course Case Competition 3"]
box:
  - label: Due
    value: "**Friday, March 26, 2027, 11:59 PM ET**, on Brightspace"
  - label: Opens
    value: "Wednesday, March 3, 2027"
  - label: Submit
    value: "One submission per team with two files: `NN_c3_live_forecast.csv` and `NN_c3_notebook.ipynb`"
  - label: Grading
    value: "5% of the course grade. 100 points: rank 40, notebook 40, peer evaluation 20"
---

## What you do

Your team forecasts the **S&P 500** from the close of Thursday, March 25, for the next trading day and for one, two, three and four weeks ahead. You submit a **range**, not one number: five quantiles for each horizon. Then the real market scores you, from Monday, March 29 to Friday, April 23, 2027.

This is the last of the three competitions, each worth 5% of the course grade. Your team is the same as in the Final Project and in Competitions 1 and 2. There are two rounds:

- **Practice round (Kaggle, not graded by score).** You forecast 26 past Thursdays to test your code and your file format.
- **Live round (Brightspace, graded).** Your team makes **one final submission**. Kaggle cannot score a month that has not happened yet, so I score it with the same published code.

Start from **nb18**: your competition notebook is nb18 adapted to your own model. nb16 teaches the random walk, volatility and the walk-forward backtest.

> **Why a range?** The direction of the market over the next month is close to a coin flip. The **size** of its moves can be forecast. A range that is honest (the truth falls below your 10% quantile about 10% of the time) and no wider than it needs to be is a real skill, and it is what this competition scores.

## Dates (Eastern Time)

| Date | What happens |
|:-------------------------|:-----------------------------------------------------------------|
| Wed Mar 3 | The practice round opens on Kaggle. Join it and form your team. |
| Thu Mar 25, 4:00 PM | The **live origin**. This close is the last price your forecast may use. |
| Thu Mar 25, 11:59 PM | The practice round closes. |
| **Fri Mar 26, 11:59 PM** | **Your submission is due on Brightspace.** The market is closed (Good Friday). |
| Mon Mar 29 to Fri Apr 23 | The live window: 20 trading days. |
| Sun Apr 25 | Results posted on Brightspace. |
| Fri Apr 30 | Final peer evaluation. |

## What to work on in class

| Session | Work on this competition |
|:-------------------------|:-----------------------------------------------------------------|
| Wed Mar 3 (nb18) | Everyone joins on Kaggle and you form `Group NN`. Run nb18. Upload `sample_submission.csv`, the random walk, as your first practice entry. |
| Fri Mar 5 | Competition 2 is due tonight, so finish it first. Then choose two challengers to the random walk: one that changes the **width** of the range and one that changes its **center or shape**. |
| Mon Mar 8 (nb19) | Write your decision rule in the notebook **before** any backtest: the smallest gain that would make you switch, and in how many parts of the backtest it must hold. Code the first challenger. |
| Wed Mar 10 (virtual) | Code the second challenger. Run the weekly backtest for all the models and describe the paired gains over the random walk. |
| Fri Mar 12 (virtual) | Check calibration, apply your rule, and choose your champion. Upload the champion's practice file. |
| Mon Mar 22 (nb17) | Write the champion statement. Fix what the practice round showed you. |
| Wed Mar 24 | Full rehearsal: a teammate who did not write the code runs the notebook in a fresh Colab runtime, twice, and gets the same file both times. |
| Fri Mar 26 | Set `DATA_END = "2027-03-25"`, choose **Run all**, validate the file, finish the statement, and upload both files. |

## The forecast

**Target.** For an origin $T$ (the close of a trading day) and a horizon $h$ in trading days, you forecast the cumulative log return of the S&P 500 in percent, $y(T, h) = 100 \ln(P_{T+h} / P_T)$, where $P$ is the daily closing level. A value of 1.5 means that the index ended about 1.5% above its origin close.

**Rows and columns.** One row per horizon, with columns `id,q10,q25,q50,q75,q90`. The quantiles are numbers in percent and never decrease from `q10` to `q90`. The live file has exactly these five rows:

| `id` | Horizon | Close that decides it |
|:---------------------|:---------------------|:------------------------------|
| `2027-03-25_h01` | 1 trading day | Mon Mar 29 |
| `2027-03-25_h05` | 5 trading days | Fri Apr 2 |
| `2027-03-25_h10` | 10 trading days | Fri Apr 9 |
| `2027-03-25_h15` | 15 trading days | Fri Apr 16 |
| `2027-03-25_h20` | 20 trading days | Fri Apr 23 |

If the market closes unexpectedly, the later dates move by the same number of trading days.

**Score: scaled pinball loss (lower is better).** For each quantile $q_\tau$ the loss is $\max(\tau (y - q_\tau),\ (\tau - 1)(y - q_\tau))$. The five losses of a row are averaged and divided by $s_T \sqrt{h}$, where $s_T$ is the standard deviation of the 252 daily log returns that end at the origin close. The score averages the five horizons and, in the practice round, the origins. nb18 has the code, and the published version is `_course_case_competition/2027S/scripts/sp500_scoring.py` in the course repository.

**Benchmark.** The random walk: median zero, and normal quantiles with the width $s_T \sqrt{h}$. Your **skill** is 1 − (your score ÷ benchmark score). Positive skill means that you beat the random walk.

## Data: download it yourself, never upload it

- There is no S&P 500 data on Kaggle. Download the daily closes in Colab with nb18's `load_sp500()`. If Yahoo Finance does not answer, save the daily history as a CSV with the columns `Date` and `Close` and use `load_sp500(csv_path=...)`.
- The index values belong to S&P Dow Jones Indices. Use them for your own coursework only. **Do not upload them** to Kaggle, Brightspace, GitHub or anywhere else, and do not share data files with other teams. If your notebook read a CSV, say so in the notebook and keep the file; I may ask to see it.
- Do not use FRED. Its terms do not allow its data in machine-learning work, not even for a class.
- You may add other free data, such as interest rates, if you download it the same way, stop it at the same cutoff, and name the source and its terms in the notebook.

## Practice round on Kaggle

1. Open the invitation link on Brightspace, choose **Join**, and accept the rules. Every member of the team does this.
2. **Form the same team again.** Kaggle does not carry teams over from Competitions 1 and 2. Do it before anyone uploads: one member opens the **Team** tab, sets the name to `Group NN` with the leading zero (for example `Group 03`), and invites the others, who accept there.
3. Get `practice_origins.csv` and `sample_submission.csv` from the **Data** tab. Forecast each origin only from prices up to that origin's close. nb18's `make_practice_file` writes the file.
4. Upload it. Your team can make up to 5 practice entries a day. You need **at least one valid entry by Thu Mar 25, 11:59 PM**.

You could look up the practice answers, because those weeks are in the past. That is why the practice score is not part of your grade. Kaggle also lets you select one final entry; in this round the choice does not change your grade.

## Your submission on Brightspace

One member uploads both files in one submission by **Fri Mar 26, 11:59 PM**. `NN` is your group number with two digits.

| File | What it is |
|:------------------------------|:------------------------------------------------------------|
| `NN_c3_live_forecast.csv` | The five live rows. For group 03: `03_c3_live_forecast.csv`. |
| `NN_c3_notebook.ipynb` | The Colab notebook that wrote that file, with your backtest, calibration check and champion statement. |

Run the live forecast **after 5:00 PM on Thursday, March 25**. Before the market closes, Yahoo returns a price in progress, not a close, and nobody could reproduce your file later. Check that the last date in your data is March 25, 2027.

## Grading (100 points)

### Rank: 40 points

> **Rank points = 40 × [0.5 + 0.5 × (N − rank) ÷ (N − 1)]**, where N is the number of ranked teams.

First place earns 40, last place earns 20, and every place in between is worth the same step. With 26 teams, tenth place earns 32.8.

- The rank uses the full-precision score. Only an exact tie shares the average rank. Nothing is adjusted afterwards.
- A missing, invalid or late file is not ranked: 0 rank points.
- If a fresh **Run all** of your notebook in Colab does not write the same file (each quantile within 0.001), the rank points are 0.

**Why 40 points here and 70 in Competitions 1 and 2?** Because one month of the market is mostly luck. On S&P 500 data since 2019, the better of two reasonable ranges wins a single month only about half to two thirds of the time. With 40 rank points, first and last place are 20 points apart, which is one point of your course grade. More of the grade is in what you control: your method.

### Notebook: 40 points

| Criterion | Points | What earns full marks |
|:-----------------------|----:|:---------------------------------------------------------------|
| Reproducible, no look-ahead | 8 | **Run all** writes the submitted file. One cutoff variable, `DATA_END`; every model sees only returns up to its origin; an assertion checks that no later data were loaded. |
| Walk-forward backtest | 8 | At least 52 weekly Thursday origins, the five horizons, the competition's `score`, and the same origins for every model. |
| Honest comparison with the random walk | 8 | The random walk and at least two challengers (one changes the width, one the center or shape). Gains described origin by origin: mean, SD, origins won, best and worst week, running total. The champion follows the rule you wrote before the backtest. |
| Calibration check | 5 | The share of outcomes inside your q25 to q75 band (target 50%) and your q10 to q90 band (target 80%), at every horizon, and what it tells you. |
| Champion statement | 6 | See below. |
| Practice round | 3 | At least one valid practice entry as `Group NN` by the deadline. |
| Readable code, AI note | 2 | Clear, commented code, and a short note on which AI tools you used and how. |

**The champion statement** is a section of the notebook of about 200 words. There is no separate memo. Write it before the live month starts, for the treasury officer in nb18, a reader with no data-science training. Say:

1. which model you submit;
2. the evidence, on the same origins as the random walk;
3. the checks: calibration, and whether a smaller or larger margin changes the choice;
4. what would change your mind;
5. what you expect from the live month: the range that holds the middle 80% of your weekly backtest scores, and how often you beat the random walk in a single week.

"We could not beat the random walk, so we submit it" is a good statement if your backtest says so. Claiming an edge that your backtest does not show loses these points, even if you finish first.

### Peer evaluation: 20 points

This part is individual. It comes from the final peer evaluation (Fri Apr 30), which covers the Final Project, the three competitions and Poster-to-Product.

### Deductions

| Problem | Points |
|:------------------------------------------------------------------------------------|------:|
| A file is not named as instructed | −10 |
| Your Kaggle team name is not `Group NN` when the practice round closes | −10 |

## Before you upload

- The team name on Kaggle is `Group NN`, and you have a valid practice entry.
- `DATA_END` is `"2027-03-25"`, and the last close in your data is from that day.
- The file has six columns and five rows, and nb18's `validate_submission` finds no problem.
- A second **Run all** in a fresh runtime wrote the same file.
- No rolling statistic or feature uses anything after its origin. This is the most common error in forecasting.
- The width of your range comes from evidence. Most of the score is about width, not direction.
