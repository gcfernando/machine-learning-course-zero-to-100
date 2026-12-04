<!-- node-id: 8.2.6; role: section -->
# Inspect rank mapping and boundary behavior
<!-- learning-navigation: start 8.2.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 13 of 31 in this chapter**
> 📍 Course step 148 of 579 · Current lesson 8.2.6
>
> **[Next → 8.2.7 Distinguish column scaling from row normalization](07-distinguish-column-scaling-from-row-normalization.md#distinguish-column-scaling-from-row-normalization)**
>
> [← Previous · 8.2.5 Fit a power transform inside training](05-fit-a-power-transform-inside-training.md#fit-a-power-transform-inside-training)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-6)

<!-- learning-navigation: end 8.2.6 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What distance does a quantile transform preserve? Fit the empirical distribution on [0,10,20,30,40]. Mapping to uniform ranks places these values at 0,0.25,0.5,0.75,1. A value twenty-five lies between the middle ranks and maps to 0.625 in this fixture. This is a nonlinear representation in general and changes physical distances and correlations.

Mapping uniform ranks to normal quantiles is another output policy. Enough representative training data are needed for tail estimates. Extreme new values saturate at the fitted range endpoints for uniform output. The mapping is therefore lossy beyond the fitted support. Compare that clipping-like behavior with min-max extrapolation. Quantile fitting still belongs inside each fitting fold.

![Input query → 25. Fitting and representation → Inspect rank mapping and boundary behavior. Checked result → 0.625.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-6.py) contains

```python
from sklearn.preprocessing import QuantileTransformer
query = 25
transform=QuantileTransformer(n_quantiles=5,output_distribution="uniform",random_state=0).fit([[0],[10],[20],[30],[40]])
encoded=transform.transform([[query]])
print(round(float(encoded[0,0]),3))
print(float(transform.inverse_transform(encoded)[0,0]))
assert 0<=encoded[0,0]<=1
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-6.py
```

Expected output

```text
0.625
25.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A value above forty maps to one and inverses to forty. Use this representation only when its geometry and tail policy suit the task. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-2-6"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 15`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-6.md) · [Fresh retry](practice/8-2-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.2.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 13 of 31 in this chapter**
> 📍 Course step 148 of 579 · Current lesson 8.2.6
>
> **[Next → 8.2.7 Distinguish column scaling from row normalization](07-distinguish-column-scaling-from-row-normalization.md#distinguish-column-scaling-from-row-normalization)**
>
> [← Previous · 8.2.5 Fit a power transform inside training](05-fit-a-power-transform-inside-training.md#fit-a-power-transform-inside-training)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-6)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-6.png)

<!-- learning-navigation: end 8.2.6 bottom -->
