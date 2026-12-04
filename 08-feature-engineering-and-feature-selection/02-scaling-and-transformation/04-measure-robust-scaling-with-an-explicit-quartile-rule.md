<!-- node-id: 8.2.4; role: section -->
# Measure robust scaling with an explicit quartile rule
<!-- learning-navigation: start 8.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 11 of 31 in this chapter**
> 📍 Course step 146 of 579 · Current lesson 8.2.4
>
> **[Next → 8.2.5 Fit a power transform inside training](05-fit-a-power-transform-inside-training.md#fit-a-power-transform-inside-training)**
>
> [← Previous · 8.2.3 State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-4)

<!-- learning-navigation: end 8.2.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What remains when a large value is scaled robustly? For [10,15,20,1000], the median is 17.5. With linearly interpolated quartiles the first quartile is 13.75 and the third is 265. The IQR is 251.25, so the extreme value still affects the small sample's fitted scale. Subtract the median and divide by IQR. Robust scaling preserves the unusual value for investigation.

This method is less sensitive to extremes than mean/standard-deviation scaling, while its behavior still depends on the distribution and quantile convention. A zero IQR requires an explicit library policy. RobustScaler uses scale one for a constant feature in this fixture. Fitting on later readings would change the comparison group and violate the contract.

![Input query → 1000. Fitting and representation → Measure robust scaling with an explicit quartile rule. Checked result → 3.9104.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-4.py) contains

```python
from sklearn.preprocessing import RobustScaler
query = 1000
scaler=RobustScaler().fit([[10],[15],[20],[1000]])
print(scaler.center_.tolist(),scaler.scale_.tolist())
print(round(float(scaler.transform([[query]])[0,0]),4))
assert scaler.center_[0]==17.5 and scaler.scale_[0]==251.25
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-4.py
```

Expected output

```text
[17.5] [251.25]
3.9104
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The raw extreme remains extreme relative to the fitted center. Robust scaling is a representation change, not deletion. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-2-4"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 20`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-4.md) · [Fresh retry](practice/8-2-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 11 of 31 in this chapter**
> 📍 Course step 146 of 579 · Current lesson 8.2.4
>
> **[Next → 8.2.5 Fit a power transform inside training](05-fit-a-power-transform-inside-training.md#fit-a-power-transform-inside-training)**
>
> [← Previous · 8.2.3 State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-4)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-4.png)

<!-- learning-navigation: end 8.2.4 bottom -->
