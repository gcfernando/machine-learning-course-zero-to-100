<!-- node-id: 12.2.3; role: section -->
# Train a small reconstruction network
<!-- learning-navigation: start 12.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 13 of 23 in this chapter**
> 📍 Course step 231 of 579 · Current lesson 12.2.3
>
> **[Next → 12.2.4 Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis)**
>
> [← Previous · 12.2.2 Treat a neighborhood embedding as a visualization](02-treat-a-neighborhood-embedding-as-a-visualization.md#treat-a-neighborhood-embedding-as-a-visualization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-2-3)

<!-- learning-navigation: end 12.2.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What signal can train a network without external labels? An autoencoder uses the input itself as a reconstruction target, passing through a constrained representation. This is a self-supervised reconstruction task. A bottleneck may compress patterns, while overly expressive networks can copy data and provide little useful structure. Denoising, regularization and later task validation can change that behavior.

This small network learns to reconstruct two related values through one hidden unit. It is a CPU bridge to Chapter 18.6, where architecture and optimization receive fuller treatment. Train only on the supplied earlier range and inspect reconstruction on a new value. High reconstruction error can indicate novelty under the representation but can also reflect model failure. It requires a separately chosen alert policy and evaluation labels before an operational claim.

![Input or setting - .5. Method - Train a small reconstruction network. Checked result - [[0.5061, 1.0136]].](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-2-3.py) contains

```python
import numpy as np
from sklearn.neural_network import MLPRegressor
query = .5
x=np.linspace(-1,1,20)
X=np.column_stack([x,2*x])
network=MLPRegressor(hidden_layer_sizes=(1,),activation="tanh",solver="lbfgs",random_state=0,max_iter=2000,tol=1e-8).fit(X,X)
raw=np.array([[query,2*query]])
reconstructed=network.predict(raw)
print(np.round(reconstructed,4).tolist())
print(round(float(np.mean((raw-reconstructed)**2)),6))
assert reconstructed.shape==raw.shape and np.isfinite(reconstructed).all()
```

Run

```text
python 12-unsupervised-learning/02-dimensionality-reduction/examples/12-2-3.py
```

Expected output

```text
[[0.5061, 1.0136]]
0.000112
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The bottleneck network is fitted on [-1,1]. A query beyond that range tests extrapolation and may have large reconstruction error. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-2-3"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = .75`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-2-3.md) · [Fresh retry](practice/12-2-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 13 of 23 in this chapter**
> 📍 Course step 231 of 579 · Current lesson 12.2.3
>
> **[Next → 12.2.4 Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis)**
>
> [← Previous · 12.2.2 Treat a neighborhood embedding as a visualization](02-treat-a-neighborhood-embedding-as-a-visualization.md#treat-a-neighborhood-embedding-as-a-visualization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-2-3)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-3.png)

<!-- learning-navigation: end 12.2.3 bottom -->
