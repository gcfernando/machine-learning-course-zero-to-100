<!-- node-id: 11.2; role: topic -->
# Bagging
<!-- learning-navigation: start 11.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 3 of 12 in this chapter**
> 📍 Course step 209 of 579 · Current lesson 11.2
>
> **[Next → 11.2.1 Bootstrap Aggregating](01-bootstrap-aggregating.md#bootstrap-aggregating)**
>
> [← Previous · 11.1 Ensemble Principles](../01-ensemble-principles/README.md#ensemble-principles)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-2)

<!-- learning-navigation: end 11.2 top -->

**Why average several fitted curves?** Three regressors trained on perturbed order samples predict minutes. Average their estimates for one new order. Bagging reduces the component of variability that changes across fits; a common bias survives the average.

![minutes = [3, 5, 7] gives 5.](../../assets/figures/11-ensemble-learning/02-bagging/figures/11-2.png)

Follow the input into the calculation. The combined prediction lies inside the range of the individual predictions.

From the course folder run `python 11-ensemble-learning/02-bagging/examples/11-2.py`. [Open the script](examples/11-2.py).

```python
minutes = [3, 5, 7]
from statistics import mean
print(mean(minutes))
```

Expected output

```text
5
```

<a id="quiz-11-2"></a>

## Practical quiz

> [!TIP]
> Change `minutes` to `[1, 5, 9]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-2.md) · [Fresh retry](practice/11-2.md). Move on when you can justify your output on a new case.

- [11.2.1 Bootstrap Aggregating](01-bootstrap-aggregating.md)
- [11.2.2 Random Forest](02-random-forest.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 11.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 3 of 12 in this chapter**
> 📍 Course step 209 of 579 · Current lesson 11.2
>
> **[Next → 11.2.1 Bootstrap Aggregating](01-bootstrap-aggregating.md#bootstrap-aggregating)**
>
> [← Previous · 11.1 Ensemble Principles](../01-ensemble-principles/README.md#ensemble-principles)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-2)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/02-bagging/figures/11-2.png)

<!-- learning-navigation: end 11.2 bottom -->
