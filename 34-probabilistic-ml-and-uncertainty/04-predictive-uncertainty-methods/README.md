<!-- node-id: 34.4; role: topic -->
# Predictive Uncertainty Methods
<!-- learning-navigation: start 34.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 10 of 13 in this chapter**
> 📍 Course step 526 of 579 · Current lesson 34.4
>
> **[Next → 34.4.1 Split Conformal Prediction](01-split-conformal-prediction.md#split-conformal-prediction)**
>
> [← Previous · 34.3.1 Factorization and Inference](../03-probabilistic-graphical-models/01-factorization-and-inference.md#factorization-and-inference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-4)

<!-- learning-navigation: end 34.4 top -->

**How wide is a residual-based prediction interval?** A frozen model predicts ten minutes. On independent calibration rows choose a suitable absolute-error cutoff q. Report [10-q,10+q] and its width. Test exchangeability before applying a calibration result to a shifted population.

![q = 2 gives 8 12 4.](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4.png)

Follow the input into the calculation. Two intervals with the same empirical coverage can impose different costs if one is much wider.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/examples/34-4.py`. [Open the script](examples/34-4.py).

```python
q = 2
print(10-q,10+q,2*q)
```

Expected output

```text
8 12 4
```

<a id="quiz-34-4"></a>

## Practical quiz

> [!TIP]
> Change `q` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-4.md) · [Fresh retry](practice/34-4.md). Move on when you can justify your output on a new case.

- [34.4.1 Split Conformal Prediction](01-split-conformal-prediction.md)
- [34.4.2 Model-Based Approaches](02-model-based-approaches.md)
- [34.4.3 Return a Set of Plausible Classes](03-return-a-set-of-plausible-classes.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 34.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 10 of 13 in this chapter**
> 📍 Course step 526 of 579 · Current lesson 34.4
>
> **[Next → 34.4.1 Split Conformal Prediction](01-split-conformal-prediction.md#split-conformal-prediction)**
>
> [← Previous · 34.3.1 Factorization and Inference](../03-probabilistic-graphical-models/01-factorization-and-inference.md#factorization-and-inference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-4)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4.png)

<!-- learning-navigation: end 34.4 bottom -->
