<!-- node-id: 30.3.2; role: section -->
# House Prices Dataset (Ames, Iowa)
<!-- learning-navigation: start 30.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 12 of 22 in this chapter**
> 📍 Course step 476 of 579 · Current lesson 30.3.2
>
> **[Next → 30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing)**
>
> [← Previous · 30.3.1 Salary and Experience Dataset](01-salary-and-experience-dataset.md#salary-and-experience-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-3-2)

<!-- learning-navigation: end 30.3.2 top -->

**Does a price model transport to a new neighborhood?** For an Ames-style project, housing prices are measured at sale time. Freeze property features available at prediction. Keep later sales for forward evaluation and compare neighborhoods when assessing transfer. On small samples report median or mean absolute error alongside counts.

![predicted = [190, 220] gives 5.0 thousands.](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-2.png)

Follow the input into the calculation. The fixture uses invented prices. Distinct neighborhoods may have different support and sale patterns.

From the course folder run `python 30-practice-datasets/03-tabular-regression-datasets/examples/30-3-2.py`. [Open the script](examples/30-3-2.py).

```python
predicted = [190, 220]
actual=[200,220]
print(sum(abs(a-p) for a,p in zip(actual,predicted))/2,'thousands')
```

Expected output

```text
5.0 thousands
```

<a id="quiz-30-3-2"></a>

## Practical quiz

> [!TIP]
> Change `predicted` to `[200, 200]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-3-2.md) · [Fresh retry](practice/30-3-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 12 of 22 in this chapter**
> 📍 Course step 476 of 579 · Current lesson 30.3.2
>
> **[Next → 30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing)**
>
> [← Previous · 30.3.1 Salary and Experience Dataset](01-salary-and-experience-dataset.md#salary-and-experience-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-3-2)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-2.png)

<!-- learning-navigation: end 30.3.2 bottom -->
