<!-- node-id: 12.3.2; role: section -->
# Compare anomaly models under a novelty contract
<!-- learning-navigation: start 12.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 18 of 23 in this chapter**
> 📍 Course step 236 of 579 · Current lesson 12.3.2
>
> **[Next → 12.3.3 Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator)**
>
> [← Previous · 12.3.1 Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-3-2)

<!-- learning-navigation: end 12.3.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What kind of normality does each detector learn? Isolation Forest scores points by ease of isolation through random partitions. One-Class SVM fits a kernel boundary around reference data and is sensitive to scaling and parameters. Local Outlier Factor compares local densities with neighboring densities. Autoencoder reconstruction error adds a representation-learning alternative developed in Chapter 18.6. Time-dependent anomalies require sequence context in Chapter 19.6.

LOF normally provides fit_predict for outlier detection on its fitting sample. With novelty=True it offers predict and scoring for new unseen rows. Do not use that mode’s new-data score on the fitting rows and assume it matches ordinary LOF. The fixture uses a clean training reference and a distinct new query, holding model settings fixed.

![Input or setting - 40. Method - Compare anomaly models under a novelty contract. Checked result - IsolationForest -1.](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-3-2.py) contains

```python
from sklearn.ensemble import IsolationForest
from sklearn.svm import OneClassSVM
from sklearn.neighbors import LocalOutlierFactor
query = 40
training=[[10],[12],[14],[16],[18],[13],[15],[11]]
models=[IsolationForest(random_state=0,contamination=.1),OneClassSVM(gamma=.05,nu=.1),LocalOutlierFactor(n_neighbors=3,novelty=True,contamination=.1)]
for model in models:
    model.fit(training)
    print(type(model).__name__,int(model.predict([[query]])[0]))
```

Run

```text
python 12-unsupervised-learning/03-anomaly-detection/examples/12-3-2.py
```

Expected output

```text
IsolationForest -1
OneClassSVM -1
LocalOutlierFactor -1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The detectors can disagree because they encode different reference geometries. Investigate those assumptions before choosing from observed final outcomes. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-3-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 14`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-3-2.md) · [Fresh retry](practice/12-3-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 18 of 23 in this chapter**
> 📍 Course step 236 of 579 · Current lesson 12.3.2
>
> **[Next → 12.3.3 Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator)**
>
> [← Previous · 12.3.1 Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-3-2)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-2.png)

<!-- learning-navigation: end 12.3.2 bottom -->
