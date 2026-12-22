---
kicker: "Course Case Competition 1"
title: "Regression: What Will This Load Cost?"
fontsize: "10pt"
box:
  - {label: Due, value: "**Friday, February 19, 2027, 11:59 PM ET**: one selected entry on Kaggle and one Brightspace submission per team"}
  - {label: Opens, value: "Monday, January 25, 2027. Kaggle team setup is due Sunday, January 31, 11:59 PM"}
  - {label: Submit, value: "On Brightspace, two files: `NN_c1_notebook.ipynb` and `NN_c1_submission.csv` (group 03: `03_c1_notebook.ipynb`)"}
  - {label: Grading, value: "5% of the course grade: rank 70, notebook 10, peer evaluation 20"}
---

## The business case

**BoilerHaul Logistics** is a freight broker. A customer asks for a price to move one truckload; BoilerHaul quotes it within minutes and only later learns what the load really cost. The **Director of Pricing** explains the stakes: *"If we guess the cost too low, we pay to move someone else's freight. If we guess too high, the customer books with a competitor."*

Your team predicts **`load_cost`**, the dollars it cost to move each load, from what BoilerHaul knows when it quotes: the route, the trailer, the goods, the dates, the schedule and the customer.

BoilerHaul is fictional and the data are **synthetic**, written for this course. No copy of the answers exists online, so your time is best spent on the model.

**Score: mean absolute error (MAE) in dollars, lower is better** (nb03). A dollar too high and a dollar too low count the same.

$$\text{MAE} = \frac{1}{n}\sum_{i=1}^{n} \left| y_i - \hat{y}_i \right|$$

**The benchmark** is a linear regression on six numeric columns. It misses by about **\$590** per load. The starter notebook builds it for you.

## The files

| File | What it is |
|------------------------------------|----------------------------------------------------------------|
| `train.csv` | 12,000 loads with their `load_cost` |
| `test.csv` | 18,000 loads to predict |
| `sample_submission.csv` | The format, `id,load_cost`, filled with the benchmark's predictions |
| `c1_data_dictionary.md` | What each of the 20 columns means |
| `c1_regression_starter_student.ipynb` | The starter notebook, ready for Colab |

Kaggle scores 30% of the test loads during the competition (the **public** leaderboard) and the other 70% when it closes (the **private** leaderboard). Your rank comes from the private one.

## Key dates (Eastern Time)

| Date | What |
|------------------------|----------------------------------------------------------------------------|
| **Mon Jan 25** | The competition opens in class |
| **Sun Jan 31, 11:59 PM** | Kaggle team setup due: everyone joined, team named `Group NN` |
| Fri Feb 12, 11:59 PM | Last moment to add or merge teammates on Kaggle |
| **Fri Feb 19, 11:59 PM** | Kaggle closes, and the Brightspace submission is due |
| Fri Feb 26 | Results posted by this day |
| Fri Apr 30 | Final peer evaluation |

## Join and name your team

1. Create a free Kaggle account, one per person.
2. Open the **invitation link** on Brightspace, click **Join**, and read and accept the rules.
3. One person opens the **Team** tab, sets the team name to **`Group NN`** with the leading zero (`Group 03`), and invites the others by Kaggle username. The others accept on the same tab.

Do this **before anyone uploads a file**: merging teams that have already submitted adds up their entries for the day. Your team is your Final Project group. Keep the same name in Competitions 2 and 3.

## One final submission

- Your team may upload up to **5 entries a day** on Kaggle. They are practice.
- Before the deadline, open **Submissions** and **select the one entry** you want ranked. Kaggle ranks exactly one per team. If you select none, Kaggle picks the one with the best public score, which may not be your best model.
- On Brightspace, make **one submission per team** with two files: the notebook that produced the selected entry, and that same submission file.

## Grading (100 points)

| Part | Points | How it is earned |
|------------------|--------:|--------------------------------------------------------------------------|
| **Rank** | 70 | Your position on the private leaderboard, both sections together |
| **Notebook** | 10 | 4 for a clean notebook (runs with **Run all**, every step inside a `Pipeline`), 4 for the evidence (your model against the benchmark on the same five folds, with `compare_paired` and a margin declared first), 2 for the champion statement, the experiment log and the AI-use note |
| **Peer evaluation** | 20 | Your teammates' ratings of your contribution, in the final peer evaluation. This part is individual |

**Rank points** $= 70 \times \left[\, 0.5 + 0.5 \times \dfrac{N - \text{rank}}{N - 1} \,\right]$, where $N$ is the number of teams with a valid final submission. First place earns 70, last place earns 35, and every place in between is worth the same step, however close the scores are.

*Example with 26 teams:*

| Rank | 1 | 2 | 8 | 14 | 20 | 26 |
|---|---:|---:|---:|---:|---:|---:|
| Rank points | 70.0 | 68.6 | 60.2 | 51.8 | 43.4 | 35.0 |

- The rank uses the full-precision private score. Only an exact tie shares the average rank.
- **If your score does not beat the benchmark, you earn 35 rank points**, whatever your rank.
- With no valid final submission, or a late one, you earn 0 rank points.
- **Your notebook must reproduce the ranked file with Run all in Colab. If it does not, the rank points are 0.**
- The scores are not adjusted afterwards: there is no curve and no bonus for being close.

| Penalty | Points |
|------------------------------------------------------------------------------------|------------:|
| A file name that does not follow `NN_c1_notebook.ipynb` and `NN_c1_submission.csv` | −10 |
| A Kaggle team name that is not `Group NN` at the deadline | −10 |

## What to work on in class

Watch the videos and submit the quiz the night before. Class starts with a quick walk through the notebook, then your team works on this case.

| Session | Notebook | What your team can finish today |
|-------------|-------------|--------------------------------------------------------------------------|
| Mon Jan 25 | nb04 | Join Kaggle, name the team, run the starter notebook and upload the benchmark. List the features you would want if you priced freight |
| Wed Jan 27 | nb05 | Use every column, turn the two dates into numbers, and fit Ridge and Lasso |
| Fri Jan 29 | group work | Final Project first. Then check that all of you are on the Kaggle team |
| Mon Feb 1 | nb06 | Put every step in one pipeline: gaps, scaling, one-hot encoding. Upload an entry that beats the benchmark |
| Wed Feb 3 | nb07 | Plot your errors against distance, equipment and region. Write down where you miss most |
| Fri Feb 5 | group work | Final Project first. Then build one ratio or product that those errors suggest |
| Mon Feb 8 | nb08 | Compare your two best models with `compare_paired` on the same five folds |
| Wed Feb 10 | nb09 | Tune the penalty with a grid search, and move your features into the pipeline |
| Fri Feb 12 | midterm | No competition work. Kaggle team changes close tonight |
| Mon Feb 15 | nb11 | Fit a tree and read its first splits: do they point to a feature you missed? |
| Wed Feb 17 | nb12 | Try a random forest and its permutation importance. Choose your champion and write its statement |
| Fri Feb 19 | group work | Restart, Run all, upload, select the entry, submit on Brightspace |

Boosting (nb13) is taught on Mon Feb 22, after this competition closes. You may read ahead and use it, and you do not need it to do well here.

## Pitfalls

- **Chasing the public leaderboard.** It uses 5,400 loads and shows one number. Your five-fold MAE uses all 12,000 training loads. Trust the folds.
- **Preparing the data outside the pipeline.** Medians, scaling and encodings must be learned inside each fold, or your score will look better than it is.
- **Using `id` as a feature.** The ids were shuffled.
- **Uploading a file you cannot rebuild.** Set `random_state=474` everywhere and run the notebook from a fresh session before you select the entry.
- **Leaving it for the last night.** Entries are capped at 5 a day, and a late entry is not ranked.
- **Working with other teams.** Share ideas in class; do not share code, files or entries outside your team.
- **AI tools** are welcome under the course policy. Say in the notebook which one you used and for what, and be ready to explain every line.
