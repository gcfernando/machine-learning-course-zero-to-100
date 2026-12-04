<!-- node-id: 12.2.2; role: section -->
# Treat a neighborhood embedding as a visualization
<!-- learning-navigation: start 12.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 12 of 23 in this chapter**
> 📍 Course step 230 of 579 · Current lesson 12.2.2
>
> **[Next → 12.2.3 Train a small reconstruction network](03-train-a-small-reconstruction-network.md#train-a-small-reconstruction-network)**
>
> [← Previous · 12.2.1 Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-2-2)

<!-- learning-navigation: end 12.2.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can a two-dimensional plot establish how far two clusters are apart? t-SNE emphasizes local neighbor relationships. Its perplexity, initialization and optimization can change the picture. Apparent inter-cluster distance, cluster area and density in the plot do not directly preserve the original geometry. A scikit-learn TSNE object has no general transform for new observations.

UMAP supports a learned transform and uses neighborhood structure with different objectives. Claims of speed or global geometry depend on settings and data. Isomap approximates geodesic distance along a neighborhood graph, Locally Linear Embedding preserves local reconstruction relationships and MDS fits pairwise dissimilarities. Inspect original-space relationships before interpreting an embedding. The fixture varies t-SNE perplexity on twenty synthetic points while keeping seed and iterations fixed. A resulting coordinate is a visualization artifact, not a feature with physical units.

![Input or setting - 4. Method - Treat a neighborhood embedding as a visualization. Checked result - 0.1046.](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-2-2.py) contains

```python
import numpy as np
from sklearn.manifold import TSNE
query = 4
rng=np.random.default_rng(7)
X=np.vstack([rng.normal(0,.1,(10,3)),rng.normal(2,.1,(10,3))])
model=TSNE(n_components=2,perplexity=query,random_state=0,max_iter=500,init="pca",learning_rate="auto")
embedding=model.fit_transform(X)
print(embedding.shape)
print(round(float(model.kl_divergence_),4))
print("new data transform",hasattr(model,"transform"))
assert np.isfinite(embedding).all()
```

Run

```text
python 12-unsupervised-learning/02-dimensionality-reduction/examples/12-2-2.py
```

Expected output

```text
(20, 2)
0.1046
new data transform False
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Perplexity is a development visualization setting. The embedding has no physical coordinate units and no fitted TSNE transform method for later rows. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-2-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 6`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-2-2.md) · [Fresh retry](practice/12-2-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 12 of 23 in this chapter**
> 📍 Course step 230 of 579 · Current lesson 12.2.2
>
> **[Next → 12.2.3 Train a small reconstruction network](03-train-a-small-reconstruction-network.md#train-a-small-reconstruction-network)**
>
> [← Previous · 12.2.1 Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-2-2)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-2.png)

<!-- learning-navigation: end 12.2.2 bottom -->
