<!-- node-id: 12.2.1; role: section -->
# Inspect a fitted linear decomposition
<!-- learning-navigation: start 12.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 11 of 23 in this chapter**
> 📍 Course step 229 of 579 · Current lesson 12.2.1
>
> **[Next → 12.2.2 Treat a neighborhood embedding as a visualization](02-treat-a-neighborhood-embedding-as-a-visualization.md#treat-a-neighborhood-embedding-as-a-visualization)**
>
> [← Previous · 12.2 Separate compression from grouping](README.md#separate-compression-from-grouping)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-2-1)

<!-- learning-navigation: end 12.2.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which directions vary most in the fitting sample? PCA centers numerical data, then uses covariance eigendirections or SVD to find orthogonal components ordered by explained variance. Scaling can change which direction dominates because raw units set the variance scale. Truncated SVD works with sparse matrices without the same centering step, commonly for latent semantic analysis of text.

ICA seeks statistically independent sources, as in separating mixed audio signals, rather than maximum variance alone. NMF requires nonnegative inputs and reconstructs them using nonnegative parts. Factor analysis models shared latent factors plus feature-specific noise. Incremental PCA processes batches, Sparse PCA encourages sparse loadings and kernel PCA uses a nonlinear kernel representation. These objectives differ, so choose using the domain and validated downstream behavior.

In this fixture query is (component count, number of fitting rows). The worked (1,4) uses all four rows, the quiz uses (2,4), and the retry fits one component on the first three rows before inspecting the complete array. The fixture inspects one versus two PCA components for a small nonlinear pair of columns. A full two-component basis can reconstruct a two-dimensional query, while a one-component projection generally loses something.

![Input or setting - (1,4). Method - Inspect a fitted linear decomposition. Checked result - (4, 1) (4, 1).](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-2-1.py) contains

```python
import numpy as np
from sklearn.decomposition import PCA,TruncatedSVD
query = (1,4)
X=np.array([[0,0],[1,1],[2,4],[3,9]],dtype=float)
pca=PCA(n_components=query[0]).fit(X[:query[1]])
svd=TruncatedSVD(n_components=1,random_state=0).fit(X)
print(np.round(pca.explained_variance_ratio_,4).tolist())
print(pca.transform(X).shape,svd.transform(X).shape)
print(round(float(np.mean((X-pca.inverse_transform(pca.transform(X)))**2)),6))
```

Run

```text
python 12-unsupervised-learning/02-dimensionality-reduction/examples/12-2-1.py
```

Expected output

```text
[0.9931]
(4, 1) (4, 1)
0.046618
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The component count changes reconstruction and shape. PCA and truncated SVD differ in centering and should not be treated as interchangeable on the same raw matrix. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-2-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = (2,4)`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-2-1.md) · [Fresh retry](practice/12-2-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 11 of 23 in this chapter**
> 📍 Course step 229 of 579 · Current lesson 12.2.1
>
> **[Next → 12.2.2 Treat a neighborhood embedding as a visualization](02-treat-a-neighborhood-embedding-as-a-visualization.md#treat-a-neighborhood-embedding-as-a-visualization)**
>
> [← Previous · 12.2 Separate compression from grouping](README.md#separate-compression-from-grouping)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-2-1)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-1.png)

<!-- learning-navigation: end 12.2.1 bottom -->
