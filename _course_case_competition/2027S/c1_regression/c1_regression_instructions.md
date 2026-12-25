---
kicker: "Course Case Competition 1"
title: "Regression: What Will This Load Cost?"
fontsize: "10pt"
box:
  - {label: Due, value: "**Friday, February 19, 2027, 11:59 PM ET**: one selected entry on Kaggle and one submission on Brightspace"}
  - {label: Opens, value: "Monday, January 25, 2027. Join Kaggle by Sunday, January 31, 11:59 PM"}
  - {label: Submit, value: "On Brightspace, two files: `NNN_c1_notebook.ipynb` and `NNN_c1_submission.csv`, where NNN is the number in your code (code `QM474-017`: `017_c1_notebook.ipynb`)"}
  - {label: Grading, value: "**Individual work.** 5% of the course grade: rank 70, notebook 30"}
---

## The business case

**BoilerHaul Logistics** is a freight broker. A customer asks for a price to move one truckload; BoilerHaul quotes it within minutes and only later learns what the load really cost. The **Director of Pricing** explains the stakes: *"If we guess the cost too low, we pay to move someone else's freight. If we guess too high, the customer books with a competitor."*

You predict **`load_cost`**, the dollars it cost to move each load, from what BoilerHaul knows when it quotes: the route, the trailer, the goods, the dates, the schedule and the customer.

**You compete on your own.** Competitions 2 and 3 are team competitions, so this is where you learn to do every step yourself.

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
| **Sun Jan 31, 11:59 PM** | Joined on Kaggle, with your code as your leaderboard name |
| **Fri Feb 19, 11:59 PM** | Kaggle closes, and the Brightspace submission is due |
| Fri Feb 26 | Results posted by this day |

## Join with your code

Everyone in the class sees the leaderboard, so it shows codes, not names. Your code looks like **`QM474-017`**. Only you and your instructors can match it to you. Find it on Brightspace, under **Grades**, in the item **Kaggle code**.

1. Create a free Kaggle account, or use the one you have. Kaggle shows your profile name and photo next to your entries, so choose a profile name you are happy to show.
2. Open the **invitation link** on Brightspace, click **Join**, and read and accept the rules.
3. Open the **Team** tab. Kaggle calls you a team of one. Change the team name to **your code**, exactly as written, and do not add anyone.

Did you join the course after January 25? Your code appears in Grades within a few days. If it does not, email Professor Moreira.

## One final submission

- You may upload up to **5 entries a day** on Kaggle. They are practice.
- Before the deadline, open **Submissions** and **select the one entry** you want ranked. Kaggle ranks exactly one per person. If you select none, Kaggle picks the one with the best public score, which may not be your best model.
- On Brightspace, make **one submission** with two files: the notebook that produced the selected entry, and that same submission file.

## Grading (100 points)

| Part | Points | How it is earned |
|------------------|--------:|--------------------------------------------------------------------------|
| **Rank** | 70 | Your position on the private leaderboard, both sections together |
| **Notebook** | 30 | Three parts, below |

**Everything graded is presented in class by Wednesday, February 10.** In the starter notebook, Step 1 works from January 25; Step 2 is for February 8 (nb08) and later.

**Rank points** $= 70 \times \left[\, 0.5 + 0.5 \times \dfrac{N - \text{rank}}{N - 1} \,\right]$, where $N$ is the number of people with a valid final submission. First place earns 70, last place earns 35, and every place in between is worth the same step, however close the scores are.

*Example with 100 people:*

| Rank | 1 | 10 | 25 | 50 | 75 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| Rank points | 70.0 | 66.8 | 61.5 | 52.7 | 43.8 | 35.0 |

- The rank uses the full-precision private score. Only an exact tie shares the average rank.
- **If your score does not beat the benchmark, you earn 35 rank points**, whatever your rank.
- With no valid final submission, or a late one, you earn 0 rank points.
- **Your notebook must reproduce the ranked file with Run all in Colab. If it does not, the rank points are 0.**
- The scores are not adjusted afterwards: there is no curve and no bonus for being close.

**Notebook points.** Each part earns all, half or none of its points.

| Notebook part | Points | What earns all of them |
|------------------|--------:|--------------------------------------------------------------------------|
| **Clean** | 12 | **Run all** works from a fresh session, and every step that learns from the data is inside a `Pipeline` |
| **Evidence** | 12 | Your model against the benchmark on the same five folds, with `compare_paired` and a margin declared before you score |
| **Decision** | 6 | The champion statement, the experiment log (one line per model) and the AI-use note |

| Penalty | Points |
|------------------------------------------------------------------------------------|------------:|
| A file name that does not follow `NNN_c1_notebook.ipynb` and `NNN_c1_submission.csv` | −10 |
| A Kaggle team name that is not your code at the deadline | −10 |

## What to work on in class

Watch the videos and submit the quiz the night before. Class starts with a quick walk through the notebook, then you work on this case. Sit with your group and talk ideas through; write your own code.

| Session | Notebook | What you can finish today |
|-------------|-------------|--------------------------------------------------------------------------|
| Mon Jan 25 | nb04 | Join Kaggle, set your code as the team name, run the starter notebook and upload the benchmark. Write the first line of your experiment log. List the features you would want |
| Wed Jan 27 | nb05 | Use every column, turn the two dates into numbers, and fit Ridge and Lasso |
| Fri Jan 29 | group work | Final Project first. Then check that your code is your Kaggle team name |
| Mon Feb 1 | nb06 | Put every step in one pipeline: gaps, scaling, one-hot encoding. Upload an entry that beats the benchmark |
| Wed Feb 3 | nb07 | Plot your errors against distance, equipment and region. Write down where you miss most |
| Fri Feb 5 | group work | Final Project first. Then build one ratio or product that those errors suggest |
| Mon Feb 8 | nb08 | Step 2 of the starter: compare your best model with the benchmark on the same five folds, with `compare_paired` |
| Wed Feb 10 | nb09 | Tune the penalty with a grid search, and move your features into the pipeline |
| Fri Feb 12 | midterm | No competition work |
| Mon Feb 15 | nb11 | Choose your champion and write its statement. Optional: fit a tree and read its first splits |
| Wed Feb 17 | nb12 | Finish the statement and the experiment log. Optional: try a random forest |
| Fri Feb 19 | group work | Restart, Run all, upload, select the entry, submit on Brightspace |

**Optional, never required:** trees (nb11), random forests (nb12) and boosting (nb13, taught after this competition closes). No notebook point depends on them.

## Pitfalls

- **Chasing the public leaderboard.** It uses 5,400 loads and shows one number. From nb08 on, your five-fold MAE uses all 12,000 training loads. Trust the folds.
- **Preparing the data outside the pipeline.** Medians, scaling and encodings must be learned inside the pipeline, or your score will look better than it is.
- **Using `id` as a feature.** The ids were shuffled.
- **Uploading a file you cannot rebuild.** Set `random_state=474` everywhere and run the notebook from a fresh session before you select the entry.
- **Leaving it for the last night.** Entries are capped at 5 a day, and a late entry is not ranked.
- **Sharing code.** Talk about ideas with anyone in the class. Do not share code, files or entries: the notebook is your own work, and you may be asked to explain any part of it.
- **AI tools** are welcome under the course policy. Say in the notebook which one you used and for what.
