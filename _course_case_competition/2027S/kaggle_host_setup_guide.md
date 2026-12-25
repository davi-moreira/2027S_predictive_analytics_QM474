# Kaggle Host Setup Guide. Competition 3: S&P 500 Forecast (practice round), Spring 2027

For Davi. Only the **practice** round is on Kaggle: Kaggle freezes a community competition's answer key at launch, and
rescoring needs Kaggle Support (reference §5), so the live round is scored with `scripts/score_live_round.py`. Kaggle
facts are from [Kaggle's Competitions Setup page](https://www.kaggle.com/docs/competitions-setup) (read again
2026-12-22); button labels may differ slightly.

**Status of the draft (2026-12-22): created, private, not launched.**
[Open the draft](https://www.kaggle.com/competitions/spring-2027-qm-47400-case-competition-3-sp500). Every field below was read
back in Kaggle after saving, and the launch checklist shows 7 of 10. Steps 2, 3, 5 and 6 are done. The three open items
(Upload Dataset, Setup Solution, Make Sandbox Submission) need the launch build: steps 1, 4 and 7.

| When | Step |
|---|---|
| January | Decide the data question (§0). If you ask S&P for permission, send the email in January. |
| **Sat Feb 27 to Tue Mar 2** | Launch build of the files (§1), upload them (§4), test (§7). |
| **Wed Mar 3, before class** | Launch (§7) and post the invitation link on Brightspace (§8). |
| Thu Mar 25, 11:59 PM ET | The practice round closes by itself. |
| Fri Mar 26 | Export the leaderboard (§9). |
| Sat Apr 24 or Sun Apr 25 | Score the live round and post the results (§9). |

---

## 0. Before you start: one decision

The hidden answer key holds derived S&P 500 returns (never index levels). Decide the data-licensing question in
reference §6 (`[[PENDING sp500-data-license]]`). If you choose to ask S&P Dow Jones Indices for permission, here is a
draft (edit freely; send it from your Purdue account):

> Subject: Permission request: classroom use of S&P 500 daily closes (Purdue QM 47400)
>
> Dear S&P DJI Index Services team,
> I teach Predictive Analytics (QM 47400) at Purdue University's Daniels School of Business. In Spring 2027 my
> students will forecast the S&P 500 in a non-commercial class competition with an ungraded practice round and one
> graded live round. Each student downloads daily closing levels for personal coursework; the course does not
> redistribute index values. The only stored derivative is a hidden answer key of cumulative log returns for about 26
> past weeks, held privately on Kaggle to score practice forecasts. May we use the index in this way, and is there an
> attribution you would like us to display?
> Thank you, Davi Moreira

## 1. Build the files (Sat Feb 27 to Tue Mar 2, 2027)

From the repo root:

```bash
export SSL_CERT_FILE=$(~/.venvs/sp500comp/bin/python -m certifi)
```

```bash
~/.venvs/sp500comp/bin/python _course_case_competition/2027S/scripts/sp500_scoring.py
```

```bash
~/.venvs/sp500comp/bin/python _course_case_competition/2027S/scripts/build_competition_files.py --last-practice-origin 2027-01-28
```

The second command must print `self-test: all checks passed`. The third builds 26 Thursday origins, **2026-07-30 to
2027-01-28**, the most recent ones whose 20-day outcome is known by then (it needs the close of Fri Feb 26 and stops if
the data are not there yet). It writes to `_adm/_competitions/2027S/c3_sp500/build/` (gitignored) and prints
`build_report.txt` with the **random-walk benchmark score**: write that number down for step 7.

| File | Goes to |
|---|---|
| `practice/solution.csv` | Kaggle **Settings › Evaluation Metric › Solution File** (hidden answer key) |
| `practice/sample_submission.csv` | Kaggle **sample submission** (it is the random-walk benchmark) and the Data tab |
| `practice/practice_origins.csv` | Kaggle **Data** tab (origins, horizons, target dates; no index values) |
| `live/live_template.csv`, `live/live_calendar.csv` | Brightspace (the live file teams fill) |

## 2. Custom metric notebook (done 2026-12-22)

The private metric is [QM474 S&P 500 scaled pinball loss](https://www.kaggle.com/code/davimoreira/qm474-s-p-500-scaled-pinball-loss).
Version 2 passed Kaggle's validation and is attached to the draft, with **Lower score is better**. If you change
`scripts/sp500_scoring.py`, or need to build the metric again:

1. **Settings › Evaluation Metric › Change Metric › Create a new metric** (or open the metric above and choose Edit). Do not use Copy & Edit on Kaggle's template: that makes an ordinary notebook, which cannot be selected as a metric.
2. Replace the code with the full contents of `_course_case_competition/2027S/scripts/sp500_scoring.py`, in one cell. **File › Import Notebook** also works, but the `.ipynb` must carry Python `language_info` metadata; without it validation fails with "Did not find metric.py in the output". `_adm/_competitions/2027S/c3_sp500/kaggle_metric_notebook.ipynb` has it.
3. In the side panel: category Regression, **Higher score is better: off** (Kaggle's default is on), Pass Complete Submission: off. Save.
4. **Save & Validate.** The run and the validation are two steps. Wait until the notebook page reads *Validation Succeeded (eligible for use as a metric)*, about two minutes.
5. Back in **Settings › Evaluation Metric**, click **Update** and check that the version number is the new one.

## 3. Create the competition (done 2026-12-22)

1. **Create › Competition › Machine Learning Competition**. Kaggle shows its hosting terms at this point; only you can accept them.
2. **Title:** `Spring 2027 QM47400 Case Competition 3: S&P 500 Forecast`
   **Subtitle:** `Practice round: forecast the range of the S&P 500 from 1 day to 4 weeks ahead`
   **URL:** `spring-2027-qm-47400-case-competition-3-sp500`
3. **Visibility:** *Private*. **Invite via:** *Invitation link*.
4. Prizes: none.

## 4. Scoring and data (needs the launch build)

1. **Settings › Evaluation Metric:** the metric must read *[Version 2]*, or the newest validated version.
2. In **Solution File**, upload **`solution.csv`** (`id, y, h, scale, origin, target_date, Usage`; Public for the earliest 13 origins, Private for the latest 13) and **`sample_submission.csv`** (`id, q10, q25, q50, q75, q90`). The id column is first in both.
3. **Data tab:** upload `sample_submission.csv` and `practice_origins.csv`. The description is already saved:

   > There is no S&P 500 data in this competition. Download the daily closes yourself in Colab with nb18's
   > `load_sp500()` and never upload index data anywhere. For every row of `practice_origins.csv`, forecast five
   > quantiles (q10, q25, q50, q75, q90) of y = 100·ln(close on target_date / close on origin), using only data up to
   > the origin close. `sample_submission.csv` is the random-walk benchmark in the exact submission format.
   >
   > License: course use only. Use these files only for QM 47400, Spring 2027.

4. **License for the data files:** *Subject to Competition Rules*, the most restrictive option Kaggle offers (saved).

## 5. Settings (saved and read back 2026-12-22)

| Kaggle field | Saved value |
|---|---|
| Start date | not set; Kaggle takes it from the launch (Wed Mar 3, 2027) |
| **End Date** | **03/26/2027 03:59:00 AM UTC = Thu Mar 25, 2027, 11:59 PM EDT** (daylight time starts Mar 14, so ET is UTC−4) |
| Private Leaderboard Release Date | blank (optional field) |
| Maximum Daily Submission Limit | 5 |
| **Scored Private Submissions** (final submissions a team may select) | **1** |
| Score Decimals to Display | 4 |
| Maximum Team Size | 4 (Kaggle's default is 10) |
| Enable Notebooks and Models | on (default) |
| Ask participants for their email addresses | off (default) |

The form has no team-merger date, no entry deadline and no rules-acceptance switch. Competition 3 has no separate
team-setup date: teams form `Group NN` again in class on Mar 3.

## 6. Text for the competition pages (saved 2026-12-22)

**Overview: Abstract**

> Forecast the range of the S&P 500 at five horizons, from 1 day to 4 weeks ahead. This is the practice round of Course
> Case Competition 3 in QM 47400, Spring 2027. The score here is not part of your grade.

**Overview: Description**

> Forecast the range of the S&P 500. For each past Thursday close in `practice_origins.csv`, submit five quantiles
> (q10, q25, q50, q75, q90) of the index's cumulative log return in percent, y = 100·ln(P[T+h]/P[T]), at
> h = 1, 5, 10, 15 and 20 trading days.
>
> This is the practice round of Course Case Competition 3 in QM 47400, Spring 2027. The score here is not part of your
> grade: use it to test your walk-forward code and your file format. The graded live forecast, from the close of
> Thu Mar 25, 2027, is one submission per team on Brightspace. Your team is your Final Project group, with the same name
> as in Competitions 1 and 2: `Group NN`.

**Overview: Evaluation**

> Submissions are scored with the scaled pinball loss (lower is better). For each row, the pinball loss
> max(τ(y − q), (τ − 1)(y − q)) is averaged over τ = 0.10, 0.25, 0.50, 0.75, 0.90 and divided by s·√h, where s is
> the standard deviation of the 252 daily log returns (percent) that end at the origin close. Rows are averaged
> within each origin, then origins are averaged. The public leaderboard uses the earliest 13 origins and the private
> leaderboard the latest 13. Submission file: `id,q10,q25,q50,q75,q90`, one row per id, quantiles never decreasing.
> The *Random walk benchmark* (median 0, normal quantiles with one-year volatility) is on the leaderboard.

**Rules.** Kaggle's standard text is kept, with this block at the top of section B:

> Only people enrolled in QM 47400, Spring 2027, may take part, in their assigned group, with the team name `Group NN`.
> Do not upload or share S&P 500 data. Each forecast must use only information available at its origin close. Each team
> may make 5 practice entries a day and select 1 final entry.

The blanks in the standard text were filled this way: title and website of this competition; sponsor "the competition
host"; prizes none; winner license none; data for competition use only; team size 4; one final submission. The sponsor's
postal address line was removed. **Read section B once before you launch**: these are the rules teams accept, in your name.

## 7. Test, then launch (Davi)

1. **Sandbox submit** `sample_submission.csv`: the score must equal the benchmark number in `build_report.txt` (4 decimals). Then designate that submission as the **Benchmark**, named *Random walk benchmark*.
2. **Perfect submission**, which must score 0:

   ```bash
   cd _adm/_competitions/2027S/c3_sp500/build/practice && python3 -c "import pandas as pd; s=pd.read_csv('solution.csv'); p=s[['id']].copy(); [p.__setitem__(c, s['y']) for c in ['q10','q25','q50','q75','q90']]; p.to_csv('perfect_submission.csv', index=False)"
   ```

3. **A broken file** (swap q10 and q90 in one row of the sample): Kaggle must reject it with *Quantiles must be non-decreasing*.
4. All launch-checklist items green, then **Launch** (or schedule it for Wed Mar 3, 8:00 AM ET = 13:00 UTC).

## 8. Invite and announce

Copy the invitation URL from the launch checklist into the Brightspace item of Competition 3, with
`course_case_competition_instructions.pdf` and `live/live_template.csv`. Ask every team to form `Group NN` before anyone
uploads: Kaggle does not carry teams over from the earlier competitions.

## 9. After the practice round closes

- **Fri Mar 26:** download the leaderboard; check that every team reads `Group NN` (−10 otherwise) and has at least one valid entry (3 notebook points).
- **Sat Apr 24 or Sun Apr 25:** score the live round from the Brightspace downloads (subfolders are fine):

  ```bash
  ~/.venvs/sp500comp/bin/python _course_case_competition/2027S/scripts/score_live_round.py --submissions <folder> --groups 26
  ```

  Add `--late NN` and `--not-reproduced NN` where they apply, and post `standings_to_post.csv` (rank, group, score,
  skill against the random walk) on Brightspace by **Sun Apr 25**. `standings.csv` has the rank points for the gradebook.
