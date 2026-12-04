<!-- node-id: 12.1.6; role: section -->
# Measure separation and agreement without confusing them
<!-- learning-navigation: start 12.1.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 8 of 23 in this chapter**
> 📍 Course step 226 of 579 · Current lesson 12.1.6
>
> **[Next → 12.1.7 Hand-trace a responsibility and inspect stability](07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability)**
>
> [← Previous · 12.1.5 Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-6)

<!-- learning-navigation: end 12.1.6 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What does a cluster score measure? Silhouette compares average within-group distance with distance to the nearest other group. It ranges from minus one to one and needs at least two groups and fewer groups than samples. Davies–Bouldin favors compact, well-separated groups with lower scores. Calinski–Harabasz compares between/within dispersion, with larger scores indicating stronger separation under that geometry.

When independent reference labels exist, Adjusted Rand Index measures pairwise agreement adjusted for chance and Normalized Mutual Information measures shared label information. Reference labels should not quietly become targets used to tune a supposedly blind discovery workflow. Stability under seeds/resampling and domain validity answer additional questions. No single score proves the groups are useful.

![Input or setting - 2. Method - Measure separation and agreement without confusing them. Checked result - 0.8313.](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-6.py) contains

```python
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score,davies_bouldin_score,calinski_harabasz_score,adjusted_rand_score
query = 2
X=[[0],[1],[2],[8],[9],[10]]
labels=KMeans(n_clusters=query,n_init=10,random_state=0).fit_predict(X)
print(round(silhouette_score(X,labels),4))
print(round(davies_bouldin_score(X,labels),4))
print(round(calinski_harabasz_score(X,labels),4))
print(round(adjusted_rand_score([0,0,0,1,1,1],labels),4))
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-6.py
```

Expected output

```text
0.8313
0.1667
96.0
1.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Scores use different criteria and directions. Compare the same representation and state which external labels were available only for evaluation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-1-6"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 3`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-6.md) · [Fresh retry](practice/12-1-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.1.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 8 of 23 in this chapter**
> 📍 Course step 226 of 579 · Current lesson 12.1.6
>
> **[Next → 12.1.7 Hand-trace a responsibility and inspect stability](07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability)**
>
> [← Previous · 12.1.5 Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-6)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-6.png)

<!-- learning-navigation: end 12.1.6 bottom -->
