<!-- node-id: 6.1; role: topic -->
# Ask questions of the training records
<!-- learning-navigation: start 6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 2 of 10 in this chapter**
> 📍 Course step 94 of 579 · Current lesson 6.1
>
> **[Next → 6.1.1 Profile a permitted fitting cohort](01-profile-development-data.md#profile-a-permitted-fitting-cohort)**
>
> [← Previous · 6 Exploratory data analysis](../README.md#exploratory-data-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-1)

<!-- learning-navigation: end 6.1 top -->

What could prevent these order records from supporting a useful prediction? You need Chapters 1 and 5, plus the split contract below. Exploratory data analysis means asking what a table contains and using evidence to decide what to investigate.

There are twelve training orders. One distance is blank and four orders were late. Count the fields available when an order is submitted separately from the answer learned later. A large item count of twenty may be a genuine bulk order. Put it on a source-review list before choosing a rule that changes it. Look for skew, clusters, trends, association and missingness. Repeated customer records, outcome recording errors and changing category spelling can create misleading patterns.

![Ask questions of the training records. Read the all-orders bar as the denominator twelve.](../../assets/figures/06-exploratory-data-analysis-eda/01-goals-of-eda/figures/6.1.png)

Read the all-orders bar as the denominator twelve. The other bars count properties of those orders and can overlap. A profile identifies questions; it cannot tell you whether the missing distance was missing at random. Record a hypothesis such as 'bulk orders may need a separate feature' and evaluate it using development data after defining the candidate. Keep the final test outside that choice.

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/01-goals-of-eda/examples/6.1.py`. The [complete script](examples/6.1.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
counts=[len(data),int(data.distance_km.isna().sum()),int(data.late.sum())]
print("orders, blank distances, late",counts)
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(["All orders","Blank distance","Late"],counts,color="#42777c")
ax.set(ylabel="Training records",ylim=(0,13),title="Training data questions")
for i,value in enumerate(counts):ax.text(i,value+.15,str(value),ha="center")
```

Expected output

```text
orders, blank distances, late [12, 1, 4]
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<a id="quiz-6-1"></a>

## Practical quiz

> [!TIP]
> On a copy of the training frame, set the first distance to missing too. Predict the three counts and explain which denominator changes. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.1.md) · [Fresh retry](practice/6.1.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [01-profile-development-data](01-profile-development-data.md)
<!-- learning-navigation: start 6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 2 of 10 in this chapter**
> 📍 Course step 94 of 579 · Current lesson 6.1
>
> **[Next → 6.1.1 Profile a permitted fitting cohort](01-profile-development-data.md#profile-a-permitted-fitting-cohort)**
>
> [← Previous · 6 Exploratory data analysis](../README.md#exploratory-data-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-1)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/01-goals-of-eda/figures/6.1.png)

<!-- learning-navigation: end 6.1 bottom -->
