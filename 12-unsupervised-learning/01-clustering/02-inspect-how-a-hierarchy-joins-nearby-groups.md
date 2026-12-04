<!-- node-id: 12.1.2; role: section -->
# Inspect how a hierarchy joins nearby groups
<!-- learning-navigation: start 12.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 4 of 23 in this chapter**
> 📍 Course step 222 of 579 · Current lesson 12.1.2
>
> **[Next → 12.1.3 Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision)**
>
> [← Previous · 12.1.1 Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-2)

<!-- learning-navigation: end 12.1.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which observations merge first? For one-dimensional values zero,one,seven,eight, the nearest pairs are zero/one and seven/eight. Agglomerative clustering starts with individual observations and joins groups. A dendrogram records merge order and height. Divisive clustering begins with a larger group and splits it.

Single linkage uses the nearest pair between clusters and can chain through bridges. Complete linkage uses the farthest pair, average linkage averages pair distances and Ward chooses merges minimizing the increase in within-cluster squared error. Ward requires Euclidean geometry. Cutting a fitted hierarchy at two clusters is a chosen resolution. AgglomerativeClustering does not provide a general predict method for unseen rows. A new-data assignment rule needs separate design and validation.

![Input or setting - "complete". Method - Inspect how a hierarchy joins nearby groups. Checked result - [[0, 1], [2, 3], [4, 5]].](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-2.py) contains

```python
from sklearn.cluster import AgglomerativeClustering
query = "complete"
model=AgglomerativeClustering(n_clusters=2,linkage=query,compute_distances=True).fit([[0],[1],[7],[8]])
print(model.labels_.tolist())
print(model.children_.tolist())
print([round(x,3) for x in model.distances_])
assert len(set(model.labels_))==2
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-2.py
```

Expected output

```text
[1, 1, 0, 0]
[[0, 1], [2, 3], [4, 5]]
[np.float64(1.0), np.float64(1.0), np.float64(8.0)]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Merge heights express the selected linkage geometry. Cluster numbers are arbitrary; compare membership and merge structure. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-1-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "single"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-2.md) · [Fresh retry](practice/12-1-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 4 of 23 in this chapter**
> 📍 Course step 222 of 579 · Current lesson 12.1.2
>
> **[Next → 12.1.3 Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision)**
>
> [← Previous · 12.1.1 Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-2)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-2.png)

<!-- learning-navigation: end 12.1.2 bottom -->
