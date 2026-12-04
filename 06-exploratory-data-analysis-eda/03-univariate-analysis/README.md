<!-- node-id: 6.3; role: topic -->
# Inspect one distribution at a time
<!-- learning-navigation: start 6.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 7 of 10 in this chapter**
> 📍 Course step 99 of 579 · Current lesson 6.3
>
> **[Next → 6.4 Describe association without claiming its cause](../04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause)**
>
> [← Previous · 6.2.2 Match a data issue to a checked action](../02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-3)

<!-- learning-navigation: end 6.3 top -->

What does the typical parcel count hide? The twelve counts sum to 61. Their mean is about 5.083 parcels. Sorting them gives middle values four and four, so the median is four. The twenty-parcel order extends the right tail.

Look first at the histogram. Its bins count observations in stated item ranges. Changing a bin boundary can change the apparent shape. The box plot marks the median and quartile spread under its plotting convention. Points beyond whiskers invite investigation. The channel bars give counts, with twelve as the total denominator.

![Inspect one distribution at a time. A distribution is the pattern of frequencies across possible values.](../../assets/figures/06-exploratory-data-analysis-eda/03-univariate-analysis/figures/6.3.png)

A distribution is the pattern of frequencies across possible values. Skew refers to asymmetry and a heavy tail to relatively frequent extreme observations under a specified comparison. Multiple modes are peaks, but a small sample can create unstable apparent peaks. A KDE smooths observations under a chosen bandwidth. Narrow bandwidths can invent noisy peaks and broad ones can hide structure. Kernel density may extend beyond possible values. For integer counts use discrete-aware bins and investigate before inferring a continuous distribution. describe reports count, mean, standard deviation, min, quartiles and max; missing values are excluded from numerical summaries.

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/03-univariate-analysis/examples/6.3.py`. The [complete script](examples/6.3.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
print("items total,mean,median",int(data["items"].sum()),round(data["items"].mean(),3),float(data["items"].median()))
print("unique item values",data["items"].nunique())
fig,axes=plt.subplots(1,3,figsize=(10,3),layout="constrained")
axes[0].hist(data["items"],bins=[0,5,10,15,20,25],edgecolor="black",color="#42777c")
axes[0].set(xlabel="Items per order",ylabel="Orders",title="Stated five-item bins")
axes[1].boxplot(data["items"])
axes[1].set(ylabel="Items per order",xticks=[1],xticklabels=["Training"],title="Quartiles and tail")
data.channel.value_counts().sort_index().plot.bar(ax=axes[2],color="#42777c",rot=0)
axes[2].set(ylabel="Orders",title="Channel frequencies")
```

Expected output

```text
items total,mean,median 61 5.083 4.0
unique item values 7
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<a id="quiz-6-3"></a>

## Practical quiz

> [!TIP]
> Use fresh item counts [1,2,2,3,12]. Compute sum, mean and median, then draw bars at the observed values and explain the tail. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.3.md) · [Fresh retry](practice/6.3.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 6.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 7 of 10 in this chapter**
> 📍 Course step 99 of 579 · Current lesson 6.3
>
> **[Next → 6.4 Describe association without claiming its cause](../04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause)**
>
> [← Previous · 6.2.2 Match a data issue to a checked action](../02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-3)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/03-univariate-analysis/figures/6.3.png)

<!-- learning-navigation: end 6.3 bottom -->
