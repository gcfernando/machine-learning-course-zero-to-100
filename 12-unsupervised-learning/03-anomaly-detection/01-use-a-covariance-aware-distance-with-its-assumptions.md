<!-- node-id: 12.3.1; role: section -->
# Use a covariance-aware distance with its assumptions
<!-- learning-navigation: start 12.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 17 of 23 in this chapter**
> 📍 Course step 235 of 579 · Current lesson 12.3.1
>
> **[Next → 12.3.2 Compare anomaly models under a novelty contract](02-compare-anomaly-models-under-a-novelty-contract.md#compare-anomaly-models-under-a-novelty-contract)**
>
> [← Previous · 12.3 Investigate an unusual observation before acting](README.md#investigate-an-unusual-observation-before-acting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-3-1)

<!-- learning-navigation: end 12.3.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How far is a point when measurements move together? Standard z-scores compare each value with a fitted mean and spread. Modified z-scores use median and MAD; IQR fences compare with training quartiles. Zero spread needs a policy. These checks are developed in 7.4.

Mahalanobis distance measures displacement using the inverse covariance, accounting for correlation among features. Under an appropriate Gaussian model it can guide density-based investigations. A singular covariance, heavy tails or contamination can invalidate a simple interpretation. Regularization or robust covariance estimation can help, but alert thresholds still need a valid development setting. The fixture fits ordinary empirical covariance on a small two-dimensional normal reference. It reports squared Mahalanobis distance, which has no original physical unit.

![Input or setting - [4,4]. Method - Use a covariance-aware distance with its assumptions. Checked result - 122.7103.](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-3-1.py) contains

```python
from sklearn.covariance import EmpiricalCovariance
query = [4,4]
training=[[0,0],[0,1],[1,0],[1,1],[.5,.4]]
model=EmpiricalCovariance().fit(training)
print(round(float(model.mahalanobis([query])[0]),4))
print(model.location_.round(3).tolist())
assert model.covariance_.shape==(2,2)
```

Run

```text
python 12-unsupervised-learning/03-anomaly-detection/examples/12-3-1.py
```

Expected output

```text
122.7103
[0.5, 0.48]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The distance depends on fitted covariance and the squared-distance convention. A threshold from an inappropriate distribution can mislead. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-3-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [.5,.5]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-3-1.md) · [Fresh retry](practice/12-3-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 17 of 23 in this chapter**
> 📍 Course step 235 of 579 · Current lesson 12.3.1
>
> **[Next → 12.3.2 Compare anomaly models under a novelty contract](02-compare-anomaly-models-under-a-novelty-contract.md#compare-anomaly-models-under-a-novelty-contract)**
>
> [← Previous · 12.3 Investigate an unusual observation before acting](README.md#investigate-an-unusual-observation-before-acting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-3-1)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-1.png)

<!-- learning-navigation: end 12.3.1 bottom -->
