<!-- node-id: 11.3.2; role: section -->
# Gradient Boosting Machines (GBM)
<!-- learning-navigation: start 11.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 8 of 12 in this chapter**
> 📍 Course step 214 of 579 · Current lesson 11.3.2
>
> **[Next → 11.3.3 Modern Gradient Boosting Libraries](03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries)**
>
> [← Previous · 11.3.1 AdaBoost](01-adaboost.md#adaboost)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-3-2)

<!-- learning-navigation: end 11.3.2 top -->

**What correction belongs in a tree leaf?** Two training residuals in one leaf are two and six. For squared error, the constant minimizing squared residual error is their mean. Add one quarter of this proposal to the current prediction of five.

![residuals = [2, 6] gives 6.0.](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3-2.png)

Follow the input into the calculation. Only rows in this training leaf contribute to its correction.

From the course folder run `python 11-ensemble-learning/03-boosting/examples/11-3-2.py`. [Open the script](examples/11-3-2.py).

```python
residuals = [2, 6]
from statistics import mean
print(5 + .25*mean(residuals))
```

Expected output

```text
6.0
```

<a id="quiz-11-3-2"></a>

## Practical quiz

> [!TIP]
> Change `residuals` to `[-2, 2]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-3-2.md) · [Fresh retry](practice/11-3-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 11.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 8 of 12 in this chapter**
> 📍 Course step 214 of 579 · Current lesson 11.3.2
>
> **[Next → 11.3.3 Modern Gradient Boosting Libraries](03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries)**
>
> [← Previous · 11.3.1 AdaBoost](01-adaboost.md#adaboost)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-3-2)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3-2.png)

<!-- learning-navigation: end 11.3.2 bottom -->
