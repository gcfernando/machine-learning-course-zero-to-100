<!-- node-id: 34.2; role: topic -->
# Probabilistic Regression
<!-- learning-navigation: start 34.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 4 of 13 in this chapter**
> 📍 Course step 520 of 579 · Current lesson 34.2
>
> **[Next → 34.2.1 Bayesian Linear Regression](01-bayesian-linear-regression.md#bayesian-linear-regression)**
>
> [← Previous · 34.1.1 Distinguish Probability, Intervals and Abstention](../01-uncertainty-and-decisions/01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-2)

<!-- learning-navigation: end 34.2 top -->

**Why add noise when predicting a future measurement?** If a fitted mean has variance one and independent new measurement noise has variance four, predictive variance is five. The posterior mean alone hides both components. The decomposition depends on the assumed observation model.

![noise_var = 4 gives 5.](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2.png)

Follow the input into the calculation. Variances add under independence. Standard deviations would combine by taking the square root after adding variances.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/examples/34-2.py`. [Open the script](examples/34-2.py).

```python
noise_var = 4
print(1+noise_var)
```

Expected output

```text
5
```

<a id="quiz-34-2"></a>

## Practical quiz

> [!TIP]
> Change `noise_var` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-2.md) · [Fresh retry](practice/34-2.md). Move on when you can justify your output on a new case.

- [34.2.1 Bayesian Linear Regression](01-bayesian-linear-regression.md)
- [34.2.2 Gaussian Process Regression](02-gaussian-process-regression.md)
- [34.2.3 Share Information Across Groups With Partial Pooling](03-share-information-across-groups-with-partial-pooling.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 34.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 4 of 13 in this chapter**
> 📍 Course step 520 of 579 · Current lesson 34.2
>
> **[Next → 34.2.1 Bayesian Linear Regression](01-bayesian-linear-regression.md#bayesian-linear-regression)**
>
> [← Previous · 34.1.1 Distinguish Probability, Intervals and Abstention](../01-uncertainty-and-decisions/01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-2)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2.png)

<!-- learning-navigation: end 34.2 bottom -->
