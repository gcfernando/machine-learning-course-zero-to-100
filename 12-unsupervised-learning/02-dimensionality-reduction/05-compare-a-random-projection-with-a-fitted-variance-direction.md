<!-- node-id: 12.2.5; role: section -->
# Compare a random projection with a fitted variance direction
<!-- learning-navigation: start 12.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 15 of 23 in this chapter**
> 📍 Course step 233 of 579 · Current lesson 12.2.5
>
> **[Next → 12.3 Investigate an unusual observation before acting](../03-anomaly-detection/README.md#investigate-an-unusual-observation-before-acting)**
>
> [← Previous · 12.2.4 Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-2-5)

<!-- learning-navigation: end 12.2.5 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Does a projection have to learn the data distribution? A Gaussian random projection uses a seeded random matrix scaled to approximately preserve distances under suitable dimension assumptions. It does not choose directions of maximum training variance. A PCA basis is estimated from training covariance. Both can lose information when only a few dimensions are retained.

Fit on twenty synthetic five-dimensional training rows, then compare the distance from zero to a fresh query before and after each mapping. This is a single-pair check. Johnson–Lindenstrauss style bounds concern enough dimensions for a finite set and tolerance, not a guarantee that every pair is preserved at dimension three. Runtime depends on hardware, input shape and implementation; record measured fitting and transform time separately when scaling beyond the small fixture.

![Input or setting - [1,2,0,0,0]. Method - Compare a random projection with a fitted variance direction. Checked result - 0.7103 0.6823.](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-2-5.py) contains

```python
import numpy as np
from sklearn.random_projection import GaussianRandomProjection
from sklearn.decomposition import PCA
query = [1,2,0,0,0]
rng=np.random.default_rng(7)
training=rng.normal(size=(20,5))
random=GaussianRandomProjection(n_components=3,random_state=7).fit(training)
pca=PCA(3).fit(training)
pair=np.array([[0,0,0,0,0],query])
raw_distance=np.linalg.norm(pair[1]-pair[0])
print(round(float(raw_distance),4))
for model in [random,pca]:
    transformed=model.transform(pair)
    distance=np.linalg.norm(transformed[1]-transformed[0])
    print(round(float(distance),4),round(float(abs(distance/raw_distance-1)),4))
```

Run

```text
python 12-unsupervised-learning/02-dimensionality-reduction/examples/12-2-5.py
```

Expected output

```text
2.2361
0.7103 0.6823
1.3703 0.3872
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The printed relative distortion applies to one new pair. It cannot establish preservation for all future points. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-2-5"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [2,1,1,0,0]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-2-5.md) · [Fresh retry](practice/12-2-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

[Measured fitting and transform times for a declared 500 × 20 / 100 × 20 workload](../evidence/projection-cost.json). These are local observations whose absolute values and ordering can change with hardware and library settings.
<!-- learning-navigation: start 12.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 15 of 23 in this chapter**
> 📍 Course step 233 of 579 · Current lesson 12.2.5
>
> **[Next → 12.3 Investigate an unusual observation before acting](../03-anomaly-detection/README.md#investigate-an-unusual-observation-before-acting)**
>
> [← Previous · 12.2.4 Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-2-5)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-5.png)

<!-- learning-navigation: end 12.2.5 bottom -->
