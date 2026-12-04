<!-- node-id: 6.1.1; role: section -->
# Profile a permitted fitting cohort
<!-- learning-navigation: start 6.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 3 of 10 in this chapter**
> 📍 Course step 95 of 579 · Current lesson 6.1.1
>
> **[Next → 6.2 Give each field a meaning before converting it](../02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it)**
>
> [← Previous · 6.1 Ask questions of the training records](README.md#ask-questions-of-the-training-records)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-1-1)

<!-- learning-navigation: end 6.1.1 top -->

Does the difference between two channel groups justify changing a delivery policy? Start with counts and a declared split. Both groups here contain six training orders.

Count the late orders in each channel. Web has zero late orders out of six and phone has four out of six. Divide by six to get observed rates zero and about 0.667. A small sample leaves considerable uncertainty. The bars below add approximate 95% Wilson intervals under an independent Bernoulli sampling model. The real process may have group or time dependence, which would require a different uncertainty method.

![Profile a permitted fitting cohort. Intervals describe the assumed sampling procedure.](../../assets/figures/06-exploratory-data-analysis-eda/01-goals-of-eda/figures/6.1.1.png)

Intervals describe the assumed sampling procedure. They do not assign a probability that one observed order will be late. Channel and other features can be related, so association alone does not establish a causal channel effect. The synthetic rows deliberately place all late events in one channel. Keep the decision in the notebook's decision log as a hypothesis. Confirm which fields exist at submission before using them. Customer disjointness and label maturity are split integrity checks. Choosing a feature after viewing labels is a model decision and belongs inside development.

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/01-goals-of-eda/examples/6.1.1.py`. The [complete script](examples/6.1.1.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
groups=data.groupby("channel",sort=True).late.agg(["sum","count"])
print(groups.to_dict("index"))
rates=groups["sum"]/groups["count"]
intervals=[wilson(int(row["sum"]),int(row["count"])) for _,row in groups.iterrows()]
print("Wilson95",[[round(x,3) for x in pair] for pair in intervals])
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(groups.index,rates,color="#42777c")
ax.errorbar(range(2),rates,yerr=[[p-lo for p,(lo,hi) in zip(rates,intervals)],[hi-p for p,(lo,hi) in zip(rates,intervals)]],fmt="none",ecolor="black",capsize=5)
ax.set(ylabel="Late orders / observed training orders",ylim=(0,1),title="Two small channel groups")
```

Expected output

```text
{'phone': {'sum': 4, 'count': 6}, 'web': {'sum': 0, 'count': 6}}
Wilson95 [[0.3, 0.903], [0.0, 0.39]]
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<a id="quiz-6-1-1"></a>

## Practical quiz

> [!TIP]
> Use a fresh comparison with one late order in four web orders and two in four phone orders. Compute both rates and Wilson intervals using the helper. Explain why eight orders alone do not identify a causal effect. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.1.1.md) · [Fresh retry](practice/6.1.1.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 6.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 3 of 10 in this chapter**
> 📍 Course step 95 of 579 · Current lesson 6.1.1
>
> **[Next → 6.2 Give each field a meaning before converting it](../02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it)**
>
> [← Previous · 6.1 Ask questions of the training records](README.md#ask-questions-of-the-training-records)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-1-1)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/01-goals-of-eda/figures/6.1.1.png)

<!-- learning-navigation: end 6.1.1 bottom -->
