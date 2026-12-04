<!-- node-id: 8.2; role: topic -->
# Choose a scale in the fitting partition
<!-- learning-navigation: start 8.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 7 of 31 in this chapter**
> 📍 Course step 142 of 579 · Current lesson 8.2
>
> **[Next → 8.2.1 Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints)**
>
> [← Previous · 8.1.4 Control a growing category vocabulary](../01-categorical-encoding/04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2)

<!-- learning-navigation: end 8.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Would a thousand-unit feature dominate a distance calculation? Scaling changes the numerical representation so an algorithm can use meaningful relative distances. Compare training values 20 and 100. Their midpoint is 60. Subtracting the minimum and dividing by the range gives 0.5. A new value 120 becomes 1.25 under the same frozen mapping.

KNN, K-Means, RBF SVMs, regularized linear models, gradient-based networks and PCA can be sensitive to scale. Comparable ranges do not guarantee equal model contribution. Decision-tree threshold order is largely preserved by strictly monotonic scaling; numerical implementation details can still matter. Standardization, min-max, robust, log, power and quantile transformations impose different geometries. Choose using the algorithm, data contract and development results, with the final test outside the choice.

![Input query → 60. Fitting and representation → Choose a scale in the fitting partition. Checked result → 0.5.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2.py) contains

```python
from sklearn.preprocessing import MinMaxScaler
query = 60
scaler=MinMaxScaler().fit([[20],[100]])
print(round(float(scaler.transform([[query]])[0,0]),3))
print(scaler.data_min_.tolist(),scaler.data_max_.tolist())
assert scaler.data_min_[0]==20 and scaler.data_max_[0]==100
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2.py
```

Expected output

```text
0.5
[20.0] [100.0]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The saved endpoints remain 20 and 100. Novel values can lie beyond the fitted range. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 50`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2.md) · [Fresh retry](practice/8-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [8.2.1 — Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md)
- [8.2.2 — Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md)
- [8.2.3 — State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md)
- [8.2.4 — Measure robust scaling with an explicit quartile rule](04-measure-robust-scaling-with-an-explicit-quartile-rule.md)
- [8.2.5 — Fit a power transform inside training](05-fit-a-power-transform-inside-training.md)
- [8.2.6 — Inspect rank mapping and boundary behavior](06-inspect-rank-mapping-and-boundary-behavior.md)
- [8.2.7 — Distinguish column scaling from row normalization](07-distinguish-column-scaling-from-row-normalization.md)
<!-- learning-navigation: start 8.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 7 of 31 in this chapter**
> 📍 Course step 142 of 579 · Current lesson 8.2
>
> **[Next → 8.2.1 Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints)**
>
> [← Previous · 8.1.4 Control a growing category vocabulary](../01-categorical-encoding/04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2.png)

<!-- learning-navigation: end 8.2 bottom -->
