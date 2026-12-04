<!-- node-id: 30.3.1; role: section -->
# Salary and Experience Dataset
<!-- learning-navigation: start 30.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 11 of 22 in this chapter**
> 📍 Course step 475 of 579 · Current lesson 30.3.1
>
> **[Next → 30.3.2 House Prices Dataset (Ames, Iowa)](02-house-prices-dataset-ames-iowa.md#house-prices-dataset-ames-iowa)**
>
> [← Previous · 30.3 Tabular Regression Datasets](README.md#tabular-regression-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-3-1)

<!-- learning-navigation: end 30.3.1 top -->

**How much does one extra year change the predicted salary?** Use a fictional salary model of 30 plus 2 per completed year, in thousands of currency units. Derive a prediction by hand and test it. A fitted association between experience and pay does not isolate a causal effect of experience.

![years = 3 gives 36 thousands.](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-1.png)

Follow the input into the calculation. Extending this linear rule far beyond the observed years assumes the same relationship continues.

From the course folder run `python 30-practice-datasets/03-tabular-regression-datasets/examples/30-3-1.py`. [Open the script](examples/30-3-1.py).

```python
years = 3
print(30+2*years,'thousands')
```

Expected output

```text
36 thousands
```

<a id="quiz-30-3-1"></a>

## Practical quiz

> [!TIP]
> Change `years` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-3-1.md) · [Fresh retry](practice/30-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 11 of 22 in this chapter**
> 📍 Course step 475 of 579 · Current lesson 30.3.1
>
> **[Next → 30.3.2 House Prices Dataset (Ames, Iowa)](02-house-prices-dataset-ames-iowa.md#house-prices-dataset-ames-iowa)**
>
> [← Previous · 30.3 Tabular Regression Datasets](README.md#tabular-regression-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-3-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-1.png)

<!-- learning-navigation: end 30.3.1 bottom -->
