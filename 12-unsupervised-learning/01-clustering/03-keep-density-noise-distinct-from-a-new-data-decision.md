<!-- node-id: 12.1.3; role: section -->
# Keep density noise distinct from a new-data decision
<!-- learning-navigation: start 12.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 5 of 23 in this chapter**
> 📍 Course step 223 of 579 · Current lesson 12.1.3
>
> **[Next → 12.1.4 Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture)**
>
> [← Previous · 12.1.2 Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-3)

<!-- learning-navigation: end 12.1.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which points have enough neighbors? In [0,0.1,0.2,3,3.1,3.2,9], a radius of 0.25 and minimum neighborhood size three creates two dense groups and leaves nine as noise. DBSCAN counts the point itself among its neighbors. The radius is eps and the required count is min_samples.

Density clusters can have curved shapes, but a single global eps can miss varying densities. HDBSCAN studies a hierarchy of density-connected groups, OPTICS records a reachability ordering and Mean Shift follows density modes using a bandwidth. Noise is a model label for sparse regions under this setup. A rare but valid event may be noise. DBSCAN’s fitted labels concern the supplied sample and do not provide a standard future predict method. Investigate rather than deleting sparse observations automatically.

![Input or setting - .25. Method - Keep density noise distinct from a new-data decision. Checked result - noise 1.](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-3.py) contains

```python
from sklearn.cluster import DBSCAN
query = .25
points=[[0],[.1],[.2],[3],[3.1],[3.2],[9]]
labels=DBSCAN(eps=query,min_samples=3).fit_predict(points)
print(labels.tolist())
print("noise",int((labels==-1).sum()))
assert len(labels)==len(points)
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-3.py
```

Expected output

```text
[0, 0, 0, 1, 1, 1, -1]
noise 1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Changing the radius changes the definition of density. A noise count is a property of the settings and sample, not a confirmed count of bad records. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-1-3"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = .15`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-3.md) · [Fresh retry](practice/12-1-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 5 of 23 in this chapter**
> 📍 Course step 223 of 579 · Current lesson 12.1.3
>
> **[Next → 12.1.4 Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture)**
>
> [← Previous · 12.1.2 Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-3)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-3.png)

<!-- learning-navigation: end 12.1.3 bottom -->
