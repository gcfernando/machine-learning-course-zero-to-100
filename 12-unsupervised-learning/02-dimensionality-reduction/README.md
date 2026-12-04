<!-- node-id: 12.2; role: topic -->
# Separate compression from grouping
<!-- learning-navigation: start 12.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 10 of 23 in this chapter**
> 📍 Course step 228 of 579 · Current lesson 12.2
>
> **[Next → 12.2.1 Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition)**
>
> [← Previous · 12.1.7 Hand-trace a responsibility and inspect stability](../01-clustering/07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-2)

<!-- learning-navigation: end 12.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What information remains in fewer coordinates? Measurements [1,2],[2,4],[3,6] lie on one line. A one-dimensional representation can retain their position along that line. This reduces coordinates without declaring discrete groups. PCA chooses directions of training variance; choosing two clusters asks a different question.

Fit the reduction using only permitted training records and reuse it for new samples. Centering, scaling and the number of components affect the representation. A component with small variance may still matter for a target. Evaluate reconstruction and the downstream task separately. Compression, denoising and visualization have different success criteria.

![Input or setting - [4,8]. Method - Separate compression from grouping. Checked result - [[4.0, 8.0]].](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-2.py) contains

```python
import numpy as np
from sklearn.decomposition import PCA
query = [4,8]
model=PCA(1).fit([[1,2],[2,4],[3,6]])
compressed=model.transform([query])
restored=model.inverse_transform(compressed)
print(compressed.shape)
print(np.round(restored,4).tolist())
print(round(float(np.mean((np.array([query])-restored)**2)),6))
```

Run

```text
python 12-unsupervised-learning/02-dimensionality-reduction/examples/12-2.py
```

Expected output

```text
(1, 1)
[[4.0, 8.0]]
0.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A reconstruction error measures lost geometry under this representation. It is not a classification accuracy or a causal grouping. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [5,10]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-2.md) · [Fresh retry](practice/12-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [12.2.1 — Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md)
- [12.2.2 — Treat a neighborhood embedding as a visualization](02-treat-a-neighborhood-embedding-as-a-visualization.md)
- [12.2.3 — Train a small reconstruction network](03-train-a-small-reconstruction-network.md)
- [12.2.4 — Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md)
- [12.2.5 — Compare a random projection with a fitted variance direction](05-compare-a-random-projection-with-a-fitted-variance-direction.md)
<!-- learning-navigation: start 12.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 10 of 23 in this chapter**
> 📍 Course step 228 of 579 · Current lesson 12.2
>
> **[Next → 12.2.1 Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition)**
>
> [← Previous · 12.1.7 Hand-trace a responsibility and inspect stability](../01-clustering/07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-2)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2.png)

<!-- learning-navigation: end 12.2 bottom -->
