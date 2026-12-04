<!-- node-id: 12.1.7; role: section -->
# Hand-trace a responsibility and inspect stability
<!-- learning-navigation: start 12.1.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 9 of 23 in this chapter**
> 📍 Course step 227 of 579 · Current lesson 12.1.7
>
> **[Next → 12.2 Separate compression from grouping](../02-dimensionality-reduction/README.md#separate-compression-from-grouping)**
>
> [← Previous · 12.1.6 Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-7)

<!-- learning-navigation: end 12.1.7 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How does one EM update differ from a hard assignment? Take two one-dimensional Gaussian components with initial means zero and ten, common variance four and equal weights. For x=5 their densities are equal, so each responsibility is one half. For x=2, the component centered at zero has much greater density. Normalize the two weighted densities by their sum.

For observations two,five,eight, compute all responsibilities, then update each mean using its responsibility-weighted average. Hard assignment would put the midpoint wholly in one group. Fuzzy c-means also uses fractional memberships, based on a distance objective with a fuzziness parameter rather than a probabilistic generative mixture. Seed and resampling instability can expose overlapping or weakly defined groups. The script computes one EM M-step for means, weights and variances, then compares K-Means seeds and a small bootstrap resample. Later EM iterations recompute responsibilities from the updated model.

![Input or setting - 5. Method - Hand-trace a responsibility and inspect stability. Checked result - [3.0022, 6.9978].](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-7.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-7.py) contains

```python
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
query = 5
points=np.array([2.,query,8.])
means=np.array([0.,10.])
weights=np.exp(-((points[:,None]-means)**2)/(2*4))
responsibility=weights/weights.sum(axis=1,keepdims=True)
updated=(responsibility*points[:,None]).sum(axis=0)/responsibility.sum(axis=0)
print(np.round(responsibility,4).tolist())
print(np.round(updated,4).tolist())
new_weights=responsibility.sum(axis=0)/len(points)
new_variances=(responsibility*(points[:,None]-updated)**2).sum(axis=0)/responsibility.sum(axis=0)
print(np.round(new_weights,4).tolist(),np.round(new_variances,4).tolist())
a=KMeans(2,n_init=1,random_state=0).fit_predict(points[:,None])
b=KMeans(2,n_init=1,random_state=1).fit_predict(points[:,None])
print(round(adjusted_rand_score(a,b),3))
assert np.allclose(responsibility.sum(axis=1),1)
bootstrap=KMeans(2,n_init=1,random_state=0).fit(points[[0,0,2],None])
full=KMeans(2,n_init=1,random_state=0).fit(points[:,None])
print(round(adjusted_rand_score(full.predict(points[:,None]),bootstrap.predict(points[:,None])),3))
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-7.py
```

Expected output

```text
[[0.9994, 0.0006], [0.5, 0.5], [0.0006, 0.9994]]
[3.0022, 6.9978]
[0.5, 0.5] [2.0088, 2.0088]
1.0
1.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The weighted update follows soft memberships. A single seed comparison can show agreement on this fixture, while broader stability needs repeated seeds and samples. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-1-7"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 4`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-7.md) · [Fresh retry](practice/12-1-7.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.1.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 9 of 23 in this chapter**
> 📍 Course step 227 of 579 · Current lesson 12.1.7
>
> **[Next → 12.2 Separate compression from grouping](../02-dimensionality-reduction/README.md#separate-compression-from-grouping)**
>
> [← Previous · 12.1.6 Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-7)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-7.png)

<!-- learning-navigation: end 12.1.7 bottom -->
