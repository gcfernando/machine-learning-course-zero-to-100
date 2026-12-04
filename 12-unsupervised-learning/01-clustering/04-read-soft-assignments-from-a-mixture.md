<!-- node-id: 12.1.4; role: section -->
# Read soft assignments from a mixture
<!-- learning-navigation: start 12.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 6 of 23 in this chapter**
> 📍 Course step 224 of 579 · Current lesson 12.1.4
>
> **[Next → 12.1.5 Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it)**
>
> [← Previous · 12.1.3 Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-4)

<!-- learning-navigation: end 12.1.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can a point plausibly belong to two groups? A Gaussian mixture models observations with weighted component densities. The responsibility of a component is its posterior share for an observation under the fitted model. The responsibilities sum to one. A point between separated fitted means can have uncertain membership even when a hard label must choose one.

Expectation-Maximization alternates computing responsibilities and updating component weights, means and covariances. It can reach a local optimum and needs regularization for degenerate covariances. Compare candidate component/covariance structures with development evidence and criteria such as AIC/BIC. These trade likelihood against model complexity under assumptions. A mixture is also a density estimate; its component labels need domain interpretation.

![Input or setting - 5. Method - Read soft assignments from a mixture. Checked result - [0.5, 0.5].](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-4.py) contains

```python
import numpy as np
from sklearn.mixture import GaussianMixture
query = 5
model=GaussianMixture(n_components=2,random_state=7,n_init=5,reg_covar=.01).fit([[0],[1],[2],[8],[9],[10]])
prob=model.predict_proba([[query]])[0]
order=np.argsort(model.means_.ravel())
print(np.round(model.means_.ravel()[order],3).tolist())
print(np.round(prob[order],4).tolist())
print(round(float(model.bic(np.array([[0],[1],[2],[8],[9],[10]]))),3))
assert np.isclose(prob.sum(),1)
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-4.py
```

Expected output

```text
[1.0, 9.0]
[0.5, 0.5]
31.872
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The ordered responsibilities describe the fitted mixture’s uncertainty, not a calibrated probability of a real-world customer type. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-1-4"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 3`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-4.md) · [Fresh retry](practice/12-1-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 6 of 23 in this chapter**
> 📍 Course step 224 of 579 · Current lesson 12.1.4
>
> **[Next → 12.1.5 Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it)**
>
> [← Previous · 12.1.3 Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-4)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-4.png)

<!-- learning-navigation: end 12.1.4 bottom -->
