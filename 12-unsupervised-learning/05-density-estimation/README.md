<!-- node-id: 12.5; role: topic -->
# Fit a density and keep its units
<!-- learning-navigation: start 12.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 22 of 23 in this chapter**
> 📍 Course step 240 of 579 · Current lesson 12.5
>
> **[Next → 12.6 Select the unsupervised task before the algorithm](../06-algorithm-summary/README.md#select-the-unsupervised-task-before-the-algorithm)**
>
> [← Previous · 12.4 Compute support, confidence and lift from baskets](../04-association-rules/README.md#compute-support-confidence-and-lift-from-baskets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-5)

<!-- learning-navigation: end 12.5 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What is the likelihood of an observed value? A histogram divides observations into bins and normalizes counts by count and bin width to estimate density. KDE centers a kernel at each fitting point, averages their contributions and uses bandwidth to control smoothing. A small bandwidth follows local detail while a large one smooths broadly. Select bandwidth on development data, for example with held-out log likelihood.

A density is not the probability of one exact continuous point. Its units are inverse input units, and its numerical value can exceed one. Integrating across an interval gives probability. Gaussian mixtures also estimate densities under component assumptions. Normalizing flows use invertible learned transformations and Jacobian adjustments, developed in Chapter 23.6. High dimensions make local density estimation difficult. Low fitted density alone does not establish a harmful event.

This one-dimensional Gaussian KDE fits earlier values zero,one,two, fixes bandwidth 0.5 and evaluates a new query. It reports log density and density. Neither query outcomes nor later point values select the bandwidth in this fixture.

![Input or setting - .5. Method - Fit a density and keep its units. Checked result - 0.3256.](../../assets/figures/12-unsupervised-learning/05-density-estimation/figures/12-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-5.py) contains

```python
import math
from sklearn.neighbors import KernelDensity
query = .5
model=KernelDensity(kernel="gaussian",bandwidth=.5).fit([[0],[1],[2]])
log_density=float(model.score_samples([[query]])[0])
print(round(log_density,4))
print(round(math.exp(log_density),4))
assert math.isfinite(log_density) and math.exp(log_density)>0
```

Run

```text
python 12-unsupervised-learning/05-density-estimation/examples/12-5.py
```

Expected output

```text
-1.1221
0.3256
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The density is in inverse measurement units and the score is log density. A low value asks for context and validation, not automatic fault labeling. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-5"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 1.0`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-5.md) · [Fresh retry](practice/12-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 22 of 23 in this chapter**
> 📍 Course step 240 of 579 · Current lesson 12.5
>
> **[Next → 12.6 Select the unsupervised task before the algorithm](../06-algorithm-summary/README.md#select-the-unsupervised-task-before-the-algorithm)**
>
> [← Previous · 12.4 Compute support, confidence and lift from baskets](../04-association-rules/README.md#compute-support-confidence-and-lift-from-baskets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-5)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/05-density-estimation/figures/12-5.png)

<!-- learning-navigation: end 12.5 bottom -->
