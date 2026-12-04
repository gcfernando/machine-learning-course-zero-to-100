<!-- node-id: 6.2.2; role: section -->
# Match a data issue to a checked action
<!-- learning-navigation: start 6.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 6 of 10 in this chapter**
> 📍 Course step 98 of 579 · Current lesson 6.2.2
>
> **[Next → 6.3 Inspect one distribution at a time](../03-univariate-analysis/README.md#inspect-one-distribution-at-a-time)**
>
> [← Previous · 6.2.1 Choose a plot that matches the kind of value](01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-2-2)

<!-- learning-navigation: end 6.2.2 top -->

Should you turn every blank into zero? The training distance has one blank. A missing route length differs from a genuine zero-length route.

Before applying a transformation, record what a valid value means. Keep the raw table. Numeric fields can need a training-fitted replacement or scale, categories a spelling rule and encoder, text a tokenizer, dates a format/timezone rule, and nested records a schema. Images need channel and resolution checks. Audio needs sampling-rate and duration checks. Video needs frame-time consistency.

![Match a data issue to a checked action. Large integers can lose precision when converted to floating point.](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.2.png)

Large integers can lose precision when converted to floating point. Preserve identifiers as text and choose an adequate numerical dtype for quantities. Geospatial values need valid latitude/longitude ranges and the intended coordinate reference system. Text normalization can change meaning, so keep the task in view. Grayscale conversion is justified only when color carries no required signal. Fit any imputation, scaling, target encoding or learned representation on the permitted training partition within each fold. A deterministic schema validation checks a declared rule and can be applied before learning. The [type/action reference](type-actions.md) lists the full chapter table.

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/02-understanding-data-types/examples/6.2.2.py`. The [complete script](examples/6.2.2.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
missing=data[["items","distance_km","channel","late"]].isna().sum()
print("missing by field",missing.to_dict())
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(missing.index,missing,color="#42777c")
ax.set(ylabel="Missing training values",ylim=(0,2),title="A blank requires a field policy")
```

Expected output

```text
missing by field {'items': 0, 'distance_km': 1, 'channel': 0, 'late': 0}
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<a id="quiz-6-2-2"></a>

## Practical quiz

> [!TIP]
> A raw count is blank, a product ID is '0004' and a route length is -2 km. Decide which need a declared missing policy, preservation or review. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.2.2.md) · [Fresh retry](practice/6.2.2.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 6.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 6 of 10 in this chapter**
> 📍 Course step 98 of 579 · Current lesson 6.2.2
>
> **[Next → 6.3 Inspect one distribution at a time](../03-univariate-analysis/README.md#inspect-one-distribution-at-a-time)**
>
> [← Previous · 6.2.1 Choose a plot that matches the kind of value](01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-2-2)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.2.png)

<!-- learning-navigation: end 6.2.2 bottom -->
