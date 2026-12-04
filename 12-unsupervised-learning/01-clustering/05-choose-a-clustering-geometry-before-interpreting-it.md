<!-- node-id: 12.1.5; role: section -->
# Choose a clustering geometry before interpreting it
<!-- learning-navigation: start 12.1.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 7 of 23 in this chapter**
> 📍 Course step 225 of 579 · Current lesson 12.1.5
>
> **[Next → 12.1.6 Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them)**
>
> [← Previous · 12.1.4 Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-5)

<!-- learning-navigation: end 12.1.5 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which similarity graph or summary should define a group? Spectral clustering forms a similarity graph and uses a graph-Laplacian representation to reveal groups. Its result depends on affinity construction and connectivity. Affinity propagation exchanges messages to choose exemplars, with preferences influencing group count. BIRCH incrementally summarizes data into clustering-feature subclusters and can apply a final clustering stage. Its threshold and branching configuration affect compression.

The fixture runs BIRCH on the same six separated scalar measurements. The threshold is chosen before fitting. Inspect how many subcluster centers the summary retains as it changes, and compare the final grouping. Summaries reduce storage while approximating the structure. A compressed representation can lose distinctions that matter for a downstream domain decision.

![Input or setting - .5. Method - Choose a clustering geometry before interpreting it. Checked result - 4.](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-5.py) contains

```python
from sklearn.cluster import Birch
query = .5
model=Birch(threshold=query,n_clusters=2).fit([[0],[1],[2],[8],[9],[10]])
print(model.labels_.tolist())
print(len(model.subcluster_centers_))
assert len(model.labels_)==6
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-5.py
```

Expected output

```text
[1, 1, 1, 0, 0, 0]
4
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Compression settings and final group count are separate choices. Inspect subclusters as well as final nominal tags. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-1-5"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 1.0`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-5.md) · [Fresh retry](practice/12-1-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.1.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 7 of 23 in this chapter**
> 📍 Course step 225 of 579 · Current lesson 12.1.5
>
> **[Next → 12.1.6 Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them)**
>
> [← Previous · 12.1.4 Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-5)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-5.png)

<!-- learning-navigation: end 12.1.5 bottom -->
