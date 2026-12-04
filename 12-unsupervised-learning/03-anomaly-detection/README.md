<!-- node-id: 12.3; role: topic -->
# Investigate an unusual observation before acting
<!-- learning-navigation: start 12.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 16 of 23 in this chapter**
> 📍 Course step 234 of 579 · Current lesson 12.3
>
> **[Next → 12.3.1 Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions)**
>
> [← Previous · 12.2.5 Compare a random projection with a fitted variance direction](../02-dimensionality-reduction/05-compare-a-random-projection-with-a-fitted-variance-direction.md#compare-a-random-projection-with-a-fitted-variance-direction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-3)

<!-- learning-navigation: end 12.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Is a distant point necessarily wrong? A novelty detector fitted on expected normal measurements can flag a new observation outside that region. An outlier detector fits a sample that may already contain unusual records. The training setting changes the interpretation of its scores.

In the fixture train on scalar readings 10 through 18. Isolation Forest uses random splits and a declared contamination setting. New forty is outside the training range and can receive a negative decision score. A sensor fault, a legitimate pressure test or a changed process can all produce unusual data. Keep raw values and check context before correction. Fit alert policies on development and compare queue volume, known outcomes and costs.

![Input or setting - 40. Method - Investigate an unusual observation before acting. Checked result - -0.0204.](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-3.py) contains

```python
from sklearn.ensemble import IsolationForest
query = 40
model=IsolationForest(random_state=7,contamination=.2).fit([[10],[12],[14],[16],[18]])
print(round(float(model.decision_function([[query]])[0]),4))
print(int(model.predict([[query]])[0]))
```

Run

```text
python 12-unsupervised-learning/03-anomaly-detection/examples/12-3.py
```

Expected output

```text
-0.0204
-1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A negative decision value flags model-defined novelty. It is not a confirmed fault label. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-3"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 14`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-3.md) · [Fresh retry](practice/12-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [12.3.1 — Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md)
- [12.3.2 — Compare anomaly models under a novelty contract](02-compare-anomaly-models-under-a-novelty-contract.md)
- [12.3.3 — Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md)
- [12.3.4 — Compare novelty alerts under a fixed queue budget](04-compare-novelty-alerts-under-a-fixed-queue-budget.md)
<!-- learning-navigation: start 12.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 16 of 23 in this chapter**
> 📍 Course step 234 of 579 · Current lesson 12.3
>
> **[Next → 12.3.1 Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions)**
>
> [← Previous · 12.2.5 Compare a random projection with a fitted variance direction](../02-dimensionality-reduction/05-compare-a-random-projection-with-a-fitted-variance-direction.md#compare-a-random-projection-with-a-fitted-variance-direction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-3)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3.png)

<!-- learning-navigation: end 12.3 bottom -->
