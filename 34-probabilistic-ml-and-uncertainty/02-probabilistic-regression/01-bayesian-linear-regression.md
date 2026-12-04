<!-- node-id: 34.2.1; role: section -->
# Bayesian Linear Regression
<!-- learning-navigation: start 34.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 5 of 13 in this chapter**
> 📍 Course step 521 of 579 · Current lesson 34.2.1
>
> **[Next → 34.2.2 Gaussian Process Regression](02-gaussian-process-regression.md#gaussian-process-regression)**
>
> [← Previous · 34.2 Probabilistic Regression](README.md#probabilistic-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-2-1)

<!-- learning-navigation: end 34.2.1 top -->

**How does one observation update a slope?** Take a zero-intercept line at x=1. The slope prior is normal with mean zero and variance one. Measurement noise is normal with variance one. One observation gives posterior precision two and posterior mean equal to half the measured y. For a new observation at x=2, parameter variance contributes four times the posterior slope variance.

![y = 4 gives mean slope 2.0 predictive variance at 2 3.0.](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-1.png)

Follow the input into the calculation. Increasing information about the slope reduces parameter uncertainty. Noise in a new observation remains.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/examples/34-2-1.py`. [Open the script](examples/34-2-1.py).

```python
y = 4
print('mean slope',y/2,'predictive variance at 2',1+4*0.5)
```

Expected output

```text
mean slope 2.0 predictive variance at 2 3.0
```

<a id="quiz-34-2-1"></a>

## Practical quiz

> [!TIP]
> Change `y` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-2-1.md) · [Fresh retry](practice/34-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 34.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 5 of 13 in this chapter**
> 📍 Course step 521 of 579 · Current lesson 34.2.1
>
> **[Next → 34.2.2 Gaussian Process Regression](02-gaussian-process-regression.md#gaussian-process-regression)**
>
> [← Previous · 34.2 Probabilistic Regression](README.md#probabilistic-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-2-1)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-1.png)

<!-- learning-navigation: end 34.2.1 bottom -->
