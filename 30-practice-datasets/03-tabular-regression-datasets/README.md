<!-- node-id: 30.3; role: topic -->
# Tabular Regression Datasets
<!-- learning-navigation: start 30.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 10 of 22 in this chapter**
> 📍 Course step 474 of 579 · Current lesson 30.3
>
> **[Next → 30.3.1 Salary and Experience Dataset](01-salary-and-experience-dataset.md#salary-and-experience-dataset)**
>
> [← Previous · 30.2.5 Iris Dataset](../02-tabular-classification-datasets/05-iris-dataset.md#iris-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-3)

<!-- learning-navigation: end 30.3 top -->

**How far off is a continuous prediction?** Regression predicts a numeric quantity. For a small synthetic price table calculate average absolute error in the original currency units. Predicting a log-transformed target requires converting predictions back before reporting currency error.

![errors = [-2, 4] gives 3.0.](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3.png)

Follow the input into the calculation. Report test size, units and a simple baseline. Equal mean errors can hide very different tail losses.

From the course folder run `python 30-practice-datasets/03-tabular-regression-datasets/examples/30-3.py`. [Open the script](examples/30-3.py).

```python
errors = [-2, 4]
print(sum(abs(e) for e in errors)/len(errors))
```

Expected output

```text
3.0
```

<a id="quiz-30-3"></a>

## Practical quiz

> [!TIP]
> Change `errors` to `[-1, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-3.md) · [Fresh retry](practice/30-3.md). Move on when you can justify your output on a new case.

- [30.3.1 Salary and Experience Dataset](01-salary-and-experience-dataset.md)
- [30.3.2 House Prices Dataset (Ames, Iowa)](02-house-prices-dataset-ames-iowa.md)
- [30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md)
- [30.3.4 Wine Quality Dataset](04-wine-quality-dataset.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 30.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 10 of 22 in this chapter**
> 📍 Course step 474 of 579 · Current lesson 30.3
>
> **[Next → 30.3.1 Salary and Experience Dataset](01-salary-and-experience-dataset.md#salary-and-experience-dataset)**
>
> [← Previous · 30.2.5 Iris Dataset](../02-tabular-classification-datasets/05-iris-dataset.md#iris-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-3)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3.png)

<!-- learning-navigation: end 30.3 bottom -->
