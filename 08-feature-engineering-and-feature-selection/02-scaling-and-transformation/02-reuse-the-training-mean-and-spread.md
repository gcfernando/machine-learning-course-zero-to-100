<!-- node-id: 8.2.2; role: section -->
# Reuse the training mean and spread
<!-- learning-navigation: start 8.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 9 of 31 in this chapter**
> 📍 Course step 144 of 579 · Current lesson 8.2.2
>
> **[Next → 8.2.3 State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain)**
>
> [← Previous · 8.2.1 Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-2)

<!-- learning-navigation: end 8.2.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What does two standard deviations above the training mean mean? With mean fifty and standard deviation ten, seventy is twenty above the mean, so its standardized value is two. Subtract the training mean and divide by training spread. NumPy's population convention, also used by StandardScaler, divides squared deviations by the row count.

The training fixture [40,60] has mean fifty and population standard deviation ten. It becomes [-1,1]. Later values need not have zero mean or unit spread. Standardization leaves distribution shape unchanged and does not require normal data. A constant column is centered to zero with scale one in StandardScaler. Centering a sparse matrix usually destroys sparsity, so use with_mean=False where appropriate.

![Input query → 70. Fitting and representation → Reuse the training mean and spread. Checked result → 2.0.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-2.py) contains

```python
from sklearn.preprocessing import StandardScaler
query = 70
scaler=StandardScaler().fit([[40],[60]])
print(scaler.mean_.tolist(),scaler.scale_.tolist())
print(float(scaler.transform([[query]])[0,0]))
constant=StandardScaler().fit([[5],[5]])
print(constant.transform([[5],[6]]).ravel().tolist())
assert scaler.mean_[0]==50 and scaler.scale_[0]==10
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-2.py
```

Expected output

```text
[50.0] [10.0]
2.0
[0.0, 1.0]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The interpretation uses training standard-deviation units. New observations reuse the same statistics. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-2-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 30`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-2.md) · [Fresh retry](practice/8-2-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 9 of 31 in this chapter**
> 📍 Course step 144 of 579 · Current lesson 8.2.2
>
> **[Next → 8.2.3 State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain)**
>
> [← Previous · 8.2.1 Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-2)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-2.png)

<!-- learning-navigation: end 8.2.2 bottom -->
