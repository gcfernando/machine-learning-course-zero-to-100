<!-- node-id: 30.3.3; role: section -->
# Boston Housing Dataset (Deprecated) → California Housing
<!-- learning-navigation: start 30.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 13 of 22 in this chapter**
> 📍 Course step 477 of 579 · Current lesson 30.3.3
>
> **[Next → 30.3.4 Wine Quality Dataset](04-wine-quality-dataset.md#wine-quality-dataset)**
>
> [← Previous · 30.3.2 House Prices Dataset (Ames, Iowa)](02-house-prices-dataset-ames-iowa.md#house-prices-dataset-ames-iowa)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-3-3)

<!-- learning-navigation: end 30.3.3 top -->

**How do you interpret the replacement housing task?** Use California Housing as the curriculum replacement for historical Boston Housing. Its target concerns an area's median house value, measured in units of 100,000 dollars. An area-level prediction cannot establish the value of an individual property. Use geographic blocks to test transfer.

![units = 2.5 gives 250000 dollars.](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-3.png)

Follow the input into the calculation. Inspect the dataset description for target censoring and representativeness before interpreting high predictions.

From the course folder run `python 30-practice-datasets/03-tabular-regression-datasets/examples/30-3-3.py`. [Open the script](examples/30-3-3.py).

```python
units = 2.5
print(round(units*100000),'dollars')
```

Expected output

```text
250000 dollars
```

<a id="quiz-30-3-3"></a>

## Practical quiz

> [!TIP]
> Change `units` to `1.2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-3-3.md) · [Fresh retry](practice/30-3-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 13 of 22 in this chapter**
> 📍 Course step 477 of 579 · Current lesson 30.3.3
>
> **[Next → 30.3.4 Wine Quality Dataset](04-wine-quality-dataset.md#wine-quality-dataset)**
>
> [← Previous · 30.3.2 House Prices Dataset (Ames, Iowa)](02-house-prices-dataset-ames-iowa.md#house-prices-dataset-ames-iowa)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-3-3)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-3.png)

<!-- learning-navigation: end 30.3.3 bottom -->
