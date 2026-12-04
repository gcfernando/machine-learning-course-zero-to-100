<!-- node-id: 6.6; role: topic -->
# Turn a profile into a reproducible question log
<!-- learning-navigation: start 6.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 10 of 10 in this chapter**
> 📍 Course step 102 of 579 · Current lesson 6.6
>
> **[Next → 7 Data cleaning and preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing)**
>
> [← Previous · 6.5 Respect order, space and representation](../05-specialized-eda/README.md#respect-order-space-and-representation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-6)

<!-- learning-navigation: end 6.6 top -->

Can a successful automated profile establish that your data is suitable? It can report patterns and enforce selected constraints, but business meaning needs a recorded contract.

Save a repeatable profile from the training table. Check row count, unique identities, a nonnegative parcel domain and missingness. A declaration such as 'twelve expected rows' is a fixture check. A decision such as 'use the median distance for missing values' is learned preparation that needs a training-only fit.

![Turn a profile into a reproducible question log. pandas summarizes tables, Seaborn maps statistical plots and Plotly saves interactive charts.](../../assets/figures/06-exploratory-data-analysis-eda/06-eda-tooling/figures/6.6.png)

pandas summarizes tables, Seaborn maps statistical plots and Plotly saves interactive charts. Automated tools such as ydata-profiling and Sweetviz can generate broad reports, but automatically inspecting final-test outcomes can influence choices and consume that holdout. Pandera expresses table schemas. Great Expectations organizes data assertions, execution and validation results. A passed assertion says its declared condition held for those inputs. It does not show that the labels are correct or the rows represent the target population. The executable chapter uses explicit pandas assertions as its CPU validation alternative. Record input hashes, commands, plots, observations, hypotheses and resulting decisions in the [train-only notebook](../training-profile.ipynb).

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/06-eda-tooling/examples/6.6.py`. The [complete script](examples/6.6.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
profile={"rows":len(data),"unique_orders":int(data.order_id.nunique()),"missing_distance":int(data.distance_km.isna().sum()),"negative_items":int((data["items"]<0).sum())}
assert profile=={"rows":12,"unique_orders":12,"missing_distance":1,"negative_items":0}
print(profile)
fig,ax=plt.subplots(figsize=(7,3),layout="constrained")
ax.axis("off")
for i,(key,value) in enumerate(profile.items()):ax.text(.03,.85-i*.22,key+" = "+str(value),fontsize=12)
ax.set_title("Checks answer declared questions")
```

Expected output

```text
{'rows': 12, 'unique_orders': 12, 'missing_distance': 1, 'negative_items': 0}
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<a id="quiz-6-6"></a>

## Practical quiz

> [!TIP]
> A profile has ten rows, ten unique order IDs, two missing distances and zero negative counts. Write assertions for those observations. Add a check rejecting a duplicated order. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.6.md) · [Fresh retry](practice/6.6.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 6.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 10 of 10 in this chapter**
> 📍 Course step 102 of 579 · Current lesson 6.6
>
> **[Next → 7 Data cleaning and preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing)**
>
> [← Previous · 6.5 Respect order, space and representation](../05-specialized-eda/README.md#respect-order-space-and-representation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-6)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/06-eda-tooling/figures/6.6.png)

<!-- learning-navigation: end 6.6 bottom -->
