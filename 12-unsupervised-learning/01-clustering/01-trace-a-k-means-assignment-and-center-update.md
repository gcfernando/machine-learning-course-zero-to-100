<!-- node-id: 12.1.1; role: section -->
# Trace a K-Means assignment and center update
<!-- learning-navigation: start 12.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 3 of 23 in this chapter**
> 📍 Course step 221 of 579 · Current lesson 12.1.1
>
> **[Next → 12.1.2 Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups)**
>
> [← Previous · 12.1 Look for groups without outcome labels](README.md#look-for-groups-without-outcome-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-1)

<!-- learning-navigation: end 12.1.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How does a center move? Start centers at zero and ten for measurements 0,2,8,10. Assign each point to the nearer center. Zero and two join the first center; eight and ten join the second. Averaging each assigned group moves the centers to one and nine. Repeating assignment and mean updates is Lloyd’s algorithm. The objective is within-cluster squared Euclidean distance, called inertia.

K-Means++ chooses spread-out initial centers. Several starts reduce sensitivity to unlucky initialization without proving a global optimum. Round, similarly spread clusters are favorable; elongated or unequal-density groups can mislead. Compare an elbow in inertia and silhouette score alongside domain usefulness. MiniBatchKMeans trades precision for streaming efficiency. K-Medoids uses representative observed points; K-Modes and K-Prototypes adapt categorical/mixed similarity. Choosing k is a development decision.

![Input or setting - [0,2,8,10]. Method - Trace a K-Means assignment and center update. Checked result - [1.0, 9.0].](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-1.py) contains

```python
import numpy as np
query = [0,2,8,10]
points=np.asarray(query,dtype=float)
centers=np.array([0.,10.])
assigned=np.argmin((points[:,None]-centers[None,:])**2,axis=1)
updated=np.array([points[assigned==i].mean() for i in [0,1]])
print(assigned.tolist())
print(updated.tolist())
print(float(np.sum((points-updated[assigned])**2)))
assert np.all(np.isfinite(updated))
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-1.py
```

Expected output

```text
[0, 0, 1, 1]
[1.0, 9.0]
4.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The mean update lowers or preserves the fixed-assignment squared-distance objective. Empty clusters need an explicit implementation policy. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-1-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [0,4,8,10]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-1.md) · [Fresh retry](practice/12-1-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 3 of 23 in this chapter**
> 📍 Course step 221 of 579 · Current lesson 12.1.1
>
> **[Next → 12.1.2 Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups)**
>
> [← Previous · 12.1 Look for groups without outcome labels](README.md#look-for-groups-without-outcome-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-1)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-1.png)

<!-- learning-navigation: end 12.1.1 bottom -->
