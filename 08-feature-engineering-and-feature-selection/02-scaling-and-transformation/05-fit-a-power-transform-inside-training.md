<!-- node-id: 8.2.5; role: section -->
# Fit a power transform inside training
<!-- learning-navigation: start 8.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 12 of 31 in this chapter**
> 📍 Course step 147 of 579 · Current lesson 8.2.5
>
> **[Next → 8.2.6 Inspect rank mapping and boundary behavior](06-inspect-rank-mapping-and-boundary-behavior.md#inspect-rank-mapping-and-boundary-behavior)**
>
> [← Previous · 8.2.4 Measure robust scaling with an explicit quartile rule](04-measure-robust-scaling-with-an-explicit-quartile-rule.md#measure-robust-scaling-with-an-explicit-quartile-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-5)

<!-- learning-navigation: end 8.2.5 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can a transform handle negative measurements? Box-Cox requires strictly positive inputs. Yeo-Johnson permits zero and negative values. Both use a parameter called lambda to select a power-family transformation from training data. Box-Cox at lambda zero becomes a log. The fitted parameter and any subsequent standardization belong to the training artifact.

The fixture fits Yeo-Johnson on [-2,-1,0,1,4,10]. Check inverse-transform parity on a new value using the same fitted object. A more Gaussian-looking marginal need not improve the task. Select transforms through development evidence and respect the domain. The model's transform output can be invertible within numerical tolerance without making its predictions unbiased.

![Input query → -1. Fitting and representation → Fit a power transform inside training. Checked result → -0.7614.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-5.py) contains

```python
import numpy as np
from sklearn.preprocessing import PowerTransformer
query = -1
transform=PowerTransformer(method="yeo-johnson").fit([[-2],[-1],[0],[1],[4],[10]])
encoded=transform.transform([[query]])
print(round(float(transform.lambdas_[0]),4))
print(round(float(encoded[0,0]),4))
restored=transform.inverse_transform(encoded)
assert np.allclose(restored,[[query]],atol=1e-8)
print(round(float(restored[0,0]),6))
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-5.py
```

Expected output

```text
0.3961
-0.7614
-1.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The lambda is learned from the fixed training array. Inverse parity checks arithmetic, while task usefulness needs separate validation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-2-5"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 2`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-5.md) · [Fresh retry](practice/8-2-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 12 of 31 in this chapter**
> 📍 Course step 147 of 579 · Current lesson 8.2.5
>
> **[Next → 8.2.6 Inspect rank mapping and boundary behavior](06-inspect-rank-mapping-and-boundary-behavior.md#inspect-rank-mapping-and-boundary-behavior)**
>
> [← Previous · 8.2.4 Measure robust scaling with an explicit quartile rule](04-measure-robust-scaling-with-an-explicit-quartile-rule.md#measure-robust-scaling-with-an-explicit-quartile-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-5)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-5.png)

<!-- learning-navigation: end 8.2.5 bottom -->
