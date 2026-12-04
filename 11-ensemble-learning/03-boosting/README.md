<!-- node-id: 11.3; role: topic -->
# Boosting
<!-- learning-navigation: start 11.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 6 of 12 in this chapter**
> 📍 Course step 212 of 579 · Current lesson 11.3
>
> **[Next → 11.3.1 AdaBoost](01-adaboost.md#adaboost)**
>
> [← Previous · 11.2.2 Random Forest](../02-bagging/02-random-forest.md#random-forest)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-3)

<!-- learning-navigation: end 11.3 top -->

**What does the next learner need to correct?** A prediction of five minutes is short by three when the training observation is eight. Squared-error boosting fits the next learner to residuals. A shrinkage rate of one half moves only halfway along its proposed correction.

![observed = 8 gives 6.5.](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3.png)

Follow the input into the calculation. Subtract the current estimate to obtain the residual before multiplying by the learning rate.

From the course folder run `python 11-ensemble-learning/03-boosting/examples/11-3.py`. [Open the script](examples/11-3.py).

```python
observed = 8
current = 5
residual = observed-current
print(current + 0.5*residual)
```

Expected output

```text
6.5
```

<a id="quiz-11-3"></a>

## Practical quiz

> [!TIP]
> Change `observed` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-3.md) · [Fresh retry](practice/11-3.md). Move on when you can justify your output on a new case.

- [11.3.1 AdaBoost](01-adaboost.md)
- [11.3.2 Gradient Boosting Machines (GBM)](02-gradient-boosting-machines-gbm.md)
- [11.3.3 Modern Gradient Boosting Libraries](03-modern-gradient-boosting-libraries.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 11.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 6 of 12 in this chapter**
> 📍 Course step 212 of 579 · Current lesson 11.3
>
> **[Next → 11.3.1 AdaBoost](01-adaboost.md#adaboost)**
>
> [← Previous · 11.2.2 Random Forest](../02-bagging/02-random-forest.md#random-forest)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-3)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3.png)

<!-- learning-navigation: end 11.3 bottom -->
