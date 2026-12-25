---
kicker: "Course Case Competition 2"
title: "Classification: Which Pets Will Have a Large Claim?"
fontsize: "10pt"
box:
  - {label: Due, value: "**Friday, March 5, 2027, 11:59 PM ET**: one selected entry on Kaggle and one Brightspace submission per team"}
  - {label: Opens, value: "Monday, February 15, 2027. Kaggle team setup is due Sunday, February 21, 11:59 PM"}
  - {label: Submit, value: "On Brightspace, two files: `NN_c2_notebook.ipynb` and `NN_c2_submission.csv` (group 03: `03_c2_notebook.ipynb`)"}
  - {label: Grading, value: "5% of the course grade: rank 70, notebook 10, peer evaluation 20"}
---

## The business case

**Thistlebrook Pet Insurance** can offer a free January check-up to **one policy in ten**. The **Vice President of Claims** explains the choice: *"A check-up in January can catch a problem before it becomes a \$3,000 surgery. But I can only call one owner in ten. Tell me who to call first."*

Your team predicts, for each policy, the probability that **`large_claim`** is 1: at least one claim above \$1,000 during 2026. You use only what Thistlebrook knew on January 1, 2026: the pet, the policy, the claims history and the household. About 14% of policies have a large claim.

Thistlebrook is fictional and the data are **synthetic**, written for this course. No copy of the answers exists online, so your time is best spent on the model.

**Score: average precision, higher is better** (nb07). The care team calls from the top of your list, so the **order** of the policies is what counts. Average precision summarizes the precision-recall curve in one number:

$$\text{AP} = \sum_{k} (R_k - R_{k-1})\, P_k$$

where $P_k$ and $R_k$ are the precision and recall when you call the first $k$ policies on your list. A perfect list scores 1; a list in random order scores about 0.14.

**The benchmark** is a logistic regression on ten numeric columns plus `species` and `plan`. Its five-fold average precision is about **0.37**. The starter notebook builds it for you.

## The files

| File | What it is |
|------------------------------------|----------------------------------------------------------------|
| `train.csv` | 16,000 policies with their `large_claim` |
| `test.csv` | 30,000 policies to rank |
| `sample_submission.csv` | The format, `id,large_claim`, filled with the benchmark's probabilities |
| `c2_data_dictionary.md` | What each of the 25 columns means |
| `c2_classification_starter_student.ipynb` | The starter notebook, ready for Colab |

Kaggle scores 30% of the test policies during the competition (the **public** leaderboard) and the other 70% when it closes (the **private** leaderboard). Your rank comes from the private one.

```{=typst}
#pagebreak()
```

## Key dates (Eastern Time)

| Date | What |
|------------------------|----------------------------------------------------------------------------|
| **Mon Feb 15** | The competition opens in class |
| **Sun Feb 21, 11:59 PM** | Kaggle team setup due: everyone joined, team named `Group NN` |
| Fri Feb 26, 11:59 PM | Last moment to add or merge teammates on Kaggle |
| **Fri Mar 5, 11:59 PM** | Kaggle closes, and the Brightspace submission is due |
| Fri Mar 12 | Results posted by this day |
| Fri Apr 30 | Final peer evaluation |

## Join and name your team

Competition 1 was individual. **From here on you compete as a team**: your Final Project group. Your `QM474-NNN` code belongs to Competition 1 only.

1. Open the **Competition 2 invitation link** on Brightspace, click **Join**, and read and accept the rules. Each person does this with their own account.
2. One person opens the **Team** tab, sets the team name to **`Group NN`** with the leading zero (`Group 03`), and invites the others by Kaggle username. The others accept on the same tab.

Do this **before anyone uploads a file**: merging teams that have already submitted adds up their entries for the day.

**If a teammate leaves the course,** your team goes on with the members it has. If only one or two of you remain, tell Professor Moreira, who may merge you with another team before team changes close on February 26.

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

*Example with 26 teams.* A team in 8th place earns $70 \times [0.5 + 0.5 \times 18/25] = 60.2$ points.

| Rank | 1 | 2 | 8 | 14 | 20 | 26 |
|---|---:|---:|---:|---:|---:|---:|
| Rank points | 70.0 | 68.6 | 60.2 | 51.8 | 43.4 | 35.0 |

- The rank uses the full-precision private score. Only an exact tie shares the average rank.
- **If your score does not beat the benchmark, you earn 35 rank points**, whatever your rank.
- With no valid final submission, or a late one, you earn 0 rank points.
- **Your notebook must reproduce the ranked file with Run all in Colab. If not, the rank points are 0.**
- The scores are not adjusted afterwards: there is no curve and no bonus for being close.

| Penalty | Points |
|------------------------------------------------------------------------------------|------------:|
| A file name that does not follow `NN_c2_notebook.ipynb` and `NN_c2_submission.csv` | −10 |
| A Kaggle team name that is not `Group NN` at the deadline | −10 |

## What to work on in class

Watch the videos and submit the quiz the night before. Class starts with a quick walk through the notebook, then your team works on the open competitions.

| Session | Notebook | What your team can finish today |
|-------------|-------------|--------------------------------------------------------------------------|
| Mon Feb 15 | nb11 | Join, form your team, run the starter notebook and upload the benchmark. Then fit a shallow tree and read its first splits |
| Wed Feb 17 | nb12 | Use every column in one pipeline and try a random forest. Upload an entry that beats the benchmark |
| Fri Feb 19 | group work | Competition 1 is due tonight, so finish it first. Then check that all of you are on the Kaggle team (due Sunday) |
| Mon Feb 22 | nb13 | Fit a boosting model and compare it with your forest on the same five folds, with `compare_paired` |
| Wed Feb 24 | nb14 | Build two or three features from pairs of columns, inside the pipeline. Keep the ones the folds support |
| Fri Feb 26 | group work | Final Project first. Then start a randomized search. Kaggle team changes close tonight |
| Mon Mar 1 | nb16 | Read permutation importance on the held-out folds, look for a feature you missed, and finish the tuning |
| Wed Mar 3 | nb18 | Competition 3 opens. Choose your Competition 2 champion and write its statement |
| Fri Mar 5 | group work | Restart, Run all, upload, select the entry, submit on Brightspace |

## Pitfalls

- **Uploading 0 and 1 instead of probabilities.** Yes-or-no answers put thousands of policies in a tie, and your list loses its order. Use `predict_proba`.
- **Reading accuracy.** A model that says "no large claim" for every policy is right about 86% of the time and helps nobody.
- **Chasing the public leaderboard.** It uses 9,000 policies and shows one number. Trust your five folds, and compare models with `compare_paired`.
- **Learning from the target outside the folds.** An average claim rate per clinic or breed must be computed inside the pipeline, or your score will look better than it is.
- **Taking a column at face value.** Read the data dictionary first: units, time windows and empty cells carry meaning.
- **Uploading a file you cannot rebuild.** Set `random_state=474` everywhere and run the notebook from a fresh session before you select the entry.
- **Working with other teams.** Share ideas in class; do not share code, files or entries outside your team.
- **AI tools** are welcome under the course policy. Say in the notebook which one you used and for what, and be ready to explain every line.
