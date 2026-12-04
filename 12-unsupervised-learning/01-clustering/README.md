<!-- node-id: 12.1; role: topic -->
# Look for groups without outcome labels
<!-- learning-navigation: start 12.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 2 of 23 in this chapter**
> 📍 Course step 220 of 579 · Current lesson 12.1
>
> **[Next → 12.1.1 Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update)**
>
> [← Previous · 12 Unsupervised learning](../README.md#unsupervised-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1)

<!-- learning-navigation: end 12.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What makes two records similar? Suppose six one-dimensional measurements are 0,1,2,8,9,10. Two compact groups are plausible because the gap from two to eight is larger than the gaps inside each group. K-Means with two centers finds centers near one and nine. New query three is closer to one. The cluster identifier is a nominal tag whose number can change with initialization; interpret centers and memberships instead.

Clustering searches for similarity under a chosen representation, metric and model. It does not discover a guaranteed natural classification or causal explanation. Scale and missing-data policies must match the domain. Select settings on development data, inspect stability and ask a domain question before using a cluster for action. A group can be stable but irrelevant to the decision.

![Input or setting - 3. Method - Look for groups without outcome labels. Checked result - 1.0.](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

![Measurements zero, one and two lie near center one. Measurements eight, nine and ten lie near center nine.](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-measurements.png)

Circles and triangles distinguish the two fitted groups. Diamonds show their means. The horizontal axis has the same unit for every point. The vertical offset only makes the centers visible and has no measurement meaning.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1.py) contains

```python
import numpy as np
from sklearn.cluster import KMeans
query = 3
model=KMeans(n_clusters=2,n_init=10,random_state=0).fit([[0],[1],[2],[8],[9],[10]])
centers=model.cluster_centers_.ravel()
assigned=model.predict([[query]])[0]
print(np.round(np.sort(centers),3).tolist())
print(round(float(centers[assigned]),3))
assert len(set(model.labels_))==2
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1.py
```

Expected output

```text
[1.0, 9.0]
1.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The nearest center gives a model-based assignment. At a tie, implementation details can choose a group, so a consequential action needs its own declared tie policy. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 7`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1.md) · [Fresh retry](practice/12-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [12.1.1 — Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md)
- [12.1.2 — Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md)
- [12.1.3 — Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md)
- [12.1.4 — Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md)
- [12.1.5 — Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md)
- [12.1.6 — Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md)
- [12.1.7 — Hand-trace a responsibility and inspect stability](07-hand-trace-a-responsibility-and-inspect-stability.md)
<!-- learning-navigation: start 12.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 2 of 23 in this chapter**
> 📍 Course step 220 of 579 · Current lesson 12.1
>
> **[Next → 12.1.1 Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update)**
>
> [← Previous · 12 Unsupervised learning](../README.md#unsupervised-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1.png)

<!-- learning-navigation: end 12.1 bottom -->
