<!-- node-id: 8.6; role: topic -->
# Reduce dimensions without using future outcomes
<!-- learning-navigation: start 8.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 29 of 31 in this chapter**
> 📍 Course step 164 of 579 · Current lesson 8.6
>
> **[Next → 8.7 Keep preprocessing and prediction together](../07-pipelines/README.md#keep-preprocessing-and-prediction-together)**
>
> [← Previous · 8.5.6 Measure how a selected feature changes across folds](../05-feature-selection/06-measure-how-a-selected-feature-changes-across-folds.md#measure-how-a-selected-feature-changes-across-folds)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-6)

<!-- learning-navigation: end 8.6 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can two correlated measurements share a smaller representation? If training rows are [1,2],[2,4],[3,6], both columns lie on one line. PCA centers the data and chooses orthogonal directions of maximal training variance. A one-component representation can reconstruct these noiseless collinear rows. Components and signs are fitted representation choices; their signs can flip without changing the reconstructed geometry.

Truncated SVD can work on sparse text matrices without the same centering step. Autoencoders learn nonlinear compression through reconstruction training. Linear Discriminant Analysis uses labels to find separating directions and therefore requires target-aware fitting boundaries. Dimension reduction can discard a low-variance feature useful for prediction. Fit the reducer inside each development fold and evaluate the downstream task, not just the variance retained.

![Input query → [4,8]. Fitting and representation → Reduce dimensions without using future outcomes. Checked result → [[4.0, 8.0]].](../../assets/figures/08-feature-engineering-and-feature-selection/06-dimensionality-reduction/figures/8-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-6.py) contains

```python
import numpy as np
from sklearn.decomposition import PCA
query = [4,8]
transform=PCA(n_components=1).fit([[1,2],[2,4],[3,6]])
encoded=transform.transform([query])
reconstructed=transform.inverse_transform(encoded)
print(transform.n_components_)
print(np.round(reconstructed,4).tolist())
print(round(float(np.mean((np.asarray([query])-reconstructed)**2)),6))
assert transform.explained_variance_ratio_[0]>.9999
```

Run

```text
python 08-feature-engineering-and-feature-selection/06-dimensionality-reduction/examples/8-6.py
```

Expected output

```text
1
[[4.0, 8.0]]
0.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A query off the fitted line has nonzero reconstruction error. Retained training variance does not guarantee preserved target information. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-6"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [5,10]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-6.md) · [Fresh retry](practice/8-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 29 of 31 in this chapter**
> 📍 Course step 164 of 579 · Current lesson 8.6
>
> **[Next → 8.7 Keep preprocessing and prediction together](../07-pipelines/README.md#keep-preprocessing-and-prediction-together)**
>
> [← Previous · 8.5.6 Measure how a selected feature changes across folds](../05-feature-selection/06-measure-how-a-selected-feature-changes-across-folds.md#measure-how-a-selected-feature-changes-across-folds)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-6)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/06-dimensionality-reduction/figures/8-6.png)

<!-- learning-navigation: end 8.6 bottom -->
