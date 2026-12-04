<!-- node-id: 8.2.1; role: section -->
# Test min-max scaling beyond its fitted endpoints
<!-- learning-navigation: start 8.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 8 of 31 in this chapter**
> 📍 Course step 143 of 579 · Current lesson 8.2.1
>
> **[Next → 8.2.2 Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread)**
>
> [← Previous · 8.2 Choose a scale in the fitting partition](README.md#choose-a-scale-in-the-fitting-partition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-1)

<!-- learning-navigation: end 8.2.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Does a fitted zero-to-one range force every future value inside it? Training [20,100] gives range eighty. For fifty, subtract twenty to get thirty, then divide by eighty to get 0.375. For 120 the result is 1.25. Clipping is an explicit additional policy, mapping that result to one. Inverse-transforming the clipped value recovers 100, so the original 120 is lost.

For endpoints a and b, add a to (b-a) times the zero-to-one result. The ordinary formula requires a nonzero fitted range. scikit-learn treats a zero fitted range with a unit scale denominator for that constant column; new values can still move away from the mapped fitting value. The script checks training constant five and novel six. Decide whether this library policy matches the feature contract. Outliers can enlarge a fitted range and squeeze ordinary observations.

![Input query → 120. Fitting and representation → Test min-max scaling beyond its fitted endpoints. Checked result → 1.25 1.0.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-1.py) contains

```python
from sklearn.preprocessing import MinMaxScaler
query = 120
plain=MinMaxScaler().fit([[20],[100]])
clipped=MinMaxScaler(clip=True).fit([[20],[100]])
a=plain.transform([[query]])
b=clipped.transform([[query]])
print(round(float(a[0,0]),3),round(float(b[0,0]),3))
print(float(clipped.inverse_transform(b)[0,0]))
constant=MinMaxScaler().fit([[5],[5]])
print(constant.transform([[5],[6]]).ravel().tolist())
assert constant.transform([[5]])[0,0]==0
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-1.py
```

Expected output

```text
1.25 1.0
100.0
[0.0, 1.0]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The clipped inverse reconstructs the boundary for out-of-range data. Constant-feature behavior is checked separately instead of dividing by zero. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-2-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 50`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-1.md) · [Fresh retry](practice/8-2-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 8 of 31 in this chapter**
> 📍 Course step 143 of 579 · Current lesson 8.2.1
>
> **[Next → 8.2.2 Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread)**
>
> [← Previous · 8.2 Choose a scale in the fitting partition](README.md#choose-a-scale-in-the-fitting-partition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-1.png)

<!-- learning-navigation: end 8.2.1 bottom -->
