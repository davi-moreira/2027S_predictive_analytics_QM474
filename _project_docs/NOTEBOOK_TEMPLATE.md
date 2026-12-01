# Notebook Structure Template

> **Canonical reference:** `notebooks/nb01_eda_splits_student.ipynb` is the reference implementation. When creating or updating notebooks, match its header format, section organization, and conventions exactly. This file documents what nb01 demonstrates.

Every student notebook MUST include these sections in order.

---

## 1. Header Cell (Markdown)

```markdown
# [Topic Title]

<hr>

<center>
<div>
<img src="https://raw.githubusercontent.com/davi-moreira/2027S_predictive_analytics_QM474/main/notebooks/figures/mgmt_474_ai_logo_02-modified.png" width="200"/>
</div>
</center>

# <center><a class="tocSkip"></center>
# <center>QM47400 Predictive Analytics</center>
# <center>Professor: Davi Moreira </center>

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/davi-moreira/2027S_predictive_analytics_QM474/blob/main/notebooks/XX_topic_student.ipynb)

---
```

**Important:** No "Day X:" prefix in titles. No date lines. Notebooks are self-paced and should not reference specific days or dates.

---

## 2. Learning Objectives (Markdown)

```markdown
## Learning Objectives

By the end of this notebook, you will be able to:

1. [Objective 1]
2. [Objective 2]
3. [Objective 3]
4. [Objective 4]
5. [Objective 5]

---
```

---

## 3. Setup Section (Code)

```python
# Standard imports
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
import warnings

# Display settings
warnings.filterwarnings('ignore')
pd.set_option('display.max_columns', None)
pd.set_option('display.precision', 3)
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)

# Set random seed for reproducibility
RANDOM_SEED = 474
np.random.seed(RANDOM_SEED)

print("✓ Setup complete!")
print(f"Random seed: {RANDOM_SEED}")
```

---

## 4. Content Sections (Numbered 1, 2, 3...)

- Clear section headers (`## 1. Title`, `## 2. Title`, etc.)
- Markdown explanation before each code cell
- Visualizations with clear labels
- Subsections as needed (`### 1.1`, `### 1.2`, etc.)

Apply the **Narrative Polish Pattern** (see `claude.md`):
- Open analytical sections with a "Why This Matters" cell anchored on a named stakeholder.
- Prefer narrative prose over bullet lists for "Reading the output" cells.
- Anticipate confusion with inline `"A question that often comes up here"` Q&A blocks.
- Bridge each section to the next with a one-sentence transition.
- Where a decision rests on judgment rather than a rule (a margin, a threshold or cost, a guardrail tolerance, a primary metric, outlier handling, an unresolved or margin-sensitive result, a removal, a forecasting switch), add a **judgment-call block** (doctrine Amendment 3, E4):

```markdown
> **A judgment call here:** *<the situation, one line>* <one paragraph to the student: what the rule settles and what it leaves open; the realistic options; the call and why in the stakeholder's terms (cost of each error, who bears it, reversibility, switching cost, burden of proof); what evidence would change it; a citation where research supports a piece of it>.
```

---

## 5. PAUSE-AND-DO Exercises (2 per notebook, ~10 min each)

### Text-only exercise (interpretation/analysis)

```markdown
## 📝 PAUSE-AND-DO Exercise X (10 minutes)

**Task:** [Clear, specific task]

---

### YOUR ANSWER HERE:

**[Question 1]:**
[Student response]

---
```

### Code exercise (students write code)

The code-exercise block has six cells in the **instructor** notebook. The student notebook strips cells 4–6.

1. Exercise prompt (markdown):
   ```markdown
   ## 📝 PAUSE-AND-DO Exercise X (10 minutes)

   **Task:** [Clear, specific task]

   ---
   ```

2. Gemini prompt (markdown):
   ```markdown
   > 💡 **Gemini Prompt:** "[Step-by-step instructions for Gemini]"
   >
   > **After running, verify:**
   > - [Expected output 1]
   > - [Expected output 2]
   ```

3. Student code cell (must NOT contain `INSTRUCTOR SOLUTION`):
   ```python
   # YOUR SOLUTION CODE HERE
   # Hint: Use the Gemini prompt above for step-by-step guidance
   ```

4. Solution heading (markdown, removed from student):
   ```markdown
   ### INSTRUCTOR SOLUTION — Exercise X
   ```

5. Solution code (code, removed from student):
   ```python
   # INSTRUCTOR SOLUTION
   # ... full solution ...
   ```

6. Reading-the-output (markdown, removed from student):
   ```markdown
   <!-- INSTRUCTOR SOLUTION -->
   ## Reading the Output
   [Narrative explanation of what the solution prints]
   ```

After the solution is stripped, the student notebook shows: prompt → Gemini guidance → empty student cell → student answer placeholder → bridge to next section.

---

## 6. Wrap-Up Section (Markdown)

```markdown
## N. Wrap-Up: Key Takeaways

### What We Learned Today:

1. [Key point 1]
2. [Key point 2]
3. [Key point 3]
4. [Key point 4]

### Remember:

> **"[Critical rule in blockquote]"**

[Closing paragraph that names the next notebook and what it builds on today's work. Often carries one final "A question that often comes up here" Q&A block.]

---
```

---

## 6b. Participation Submission Cell (Markdown) — canonical text, identical in every notebook

```markdown
## N. Participation Assignment Submission Instructions

### To submit this notebook

1. **Complete every PAUSE-AND-DO exercise:** fill in each `# YOUR SOLUTION CODE HERE` cell and each "YOUR FINDINGS HERE" cell.
2. **Run all cells:** `Runtime → Run all`, and check that every cell runs without an error.
3. **Download the notebook:** `File → Download → Download .ipynb`.
4. **Upload the `.ipynb` file** to this notebook's participation assignment on Brightspace by 11:59 PM ET on the day the notebook is taught.

### Before you submit, check

- [ ] Every PAUSE-AND-DO cell is filled in
- [ ] The notebook runs from top to bottom and its outputs are visible
- [ ] You are uploading the `.ipynb` file itself, not a link, a PDF or a screenshot
- [ ] You can explain every line of code you wrote

### Next step

Take this notebook's **quiz** on Brightspace.

---
```

Notebook-specific checks may be added as extra checklist lines; the four steps stay word for word (they mirror the Brightspace instruction PDF `participation_pause_and_do`).

---

## 7. Bibliography (Markdown)

```markdown
## N+1. Bibliography

**Scientific references**

- James, G., Witten, D., Hastie, T., Tibshirani, R., & Taylor, J. (2023). *An introduction to statistical learning: With applications in Python*. Springer. https://doi.org/10.1007/978-3-031-38747-0 — <what it supports here; chapter>
- [Every source cited in the text, copied verbatim from `_project_docs/REFERENCES.md`, alphabetical]

**Software and learning resources**

- scikit-learn User Guide: [Relevant section](URL)

---
```

Copy every scientific entry verbatim from `_project_docs/REFERENCES.md` (the verified library) and cite it author–year in the text where the claim is made. Software documentation and tutorials go only under "Software and learning resources". Course decisions (splits, fold count, margins, the four outcomes, deployment bars) are stated as course decisions, not attributed to a paper.

---

## 8. Thank You Cell (Markdown, final cell)

```markdown
<center>

Thank you!

</center>
```

---

## Naming Conventions

- **Student notebook:** `nbNN_topic_student.ipynb` (committed, rendered, published)
- **Instructor notebook:** `nbNN_topic_instructor.ipynb` (gitignored, local only)
- **Variables:** `lowercase_with_underscores`
- **Constants:** `UPPERCASE` (e.g., `RANDOM_SEED = 474`)
- **Emoji vocabulary:** `✓` success, `⚠️` warning, `📝` exercise, `💡` insight

## Style Guidelines (Load-Bearing Values)

| Setting | Value |
|---|---|
| Random seed | `RANDOM_SEED = 474` |
| Data split | 60/20/20 in nb01–nb07 (and nb08's motivation); 80/20 from nb09 (nb16 and the 2027S nb18 temporal) |
| CV folds | 5 everywhere: outer, inner, grid search (nested = 5 × 5) |
| Figure size | `plt.rcParams['figure.figsize'] = (10, 6)` |
| Display precision | `pd.set_option('display.precision', 3)` in nb00–nb03; `4` from nb04 on |
| Money in markdown | Always escape: `\$50,000` (unescaped `$` triggers LaTeX in Colab) |
