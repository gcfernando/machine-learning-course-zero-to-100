<!-- node-id: 34.2.2; role: section -->
# Gaussian Process Regression
<!-- learning-navigation: start 34.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 6 of 13 in this chapter**
> 📍 Course step 522 of 579 · Current lesson 34.2.2
>
> **[Next → 34.2.3 Share Information Across Groups With Partial Pooling](03-share-information-across-groups-with-partial-pooling.md#share-information-across-groups-with-partial-pooling)**
>
> [← Previous · 34.2.1 Bayesian Linear Regression](01-bayesian-linear-regression.md#bayesian-linear-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-2-2)

<!-- learning-navigation: end 34.2.2 top -->

**How strongly do two input locations share information?** A unit-variance radial basis function kernel has covariance exp(-distance²/2) for length scale one. Two points at distance zero therefore have covariance one. The two-point prior covariance matrix has diagonal ones and the calculated off-diagonal entries. Add measurement noise to the diagonal for fitting.

![distance = 1 gives 0.607.](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-2.png)

Follow the input into the calculation. A longer length scale strengthens distant correlations. Extrapolation beyond observations depends on the prior mean and kernel.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/examples/34-2-2.py`. [Open the script](examples/34-2-2.py).

```python
distance = 1
import math
print(round(math.exp(-distance**2/2),3))
```

Expected output

```text
0.607
```

<a id="quiz-34-2-2"></a>

## Practical quiz

> [!TIP]
> Change `distance` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-2-2.md) · [Fresh retry](practice/34-2-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 34.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 6 of 13 in this chapter**
> 📍 Course step 522 of 579 · Current lesson 34.2.2
>
> **[Next → 34.2.3 Share Information Across Groups With Partial Pooling](03-share-information-across-groups-with-partial-pooling.md#share-information-across-groups-with-partial-pooling)**
>
> [← Previous · 34.2.1 Bayesian Linear Regression](01-bayesian-linear-regression.md#bayesian-linear-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-2-2)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-2.png)

<!-- learning-navigation: end 34.2.2 bottom -->
