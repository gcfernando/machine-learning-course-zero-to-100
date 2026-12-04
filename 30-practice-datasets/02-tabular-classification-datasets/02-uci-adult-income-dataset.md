<!-- node-id: 30.2.2; role: section -->
# UCI Adult Income Dataset
<!-- learning-navigation: start 30.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 6 of 22 in this chapter**
> 📍 Course step 470 of 579 · Current lesson 30.2.2
>
> **[Next → 30.2.3 Bank Marketing Dataset](03-bank-marketing-dataset.md#bank-marketing-dataset)**
>
> [← Previous · 30.2.1 Titanic Dataset](01-titanic-dataset.md#titanic-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2-2)

<!-- learning-navigation: end 30.2.2 top -->

**Does each demographic group have enough evaluated cases?** In an Adult Income-style binary task, demographic slices may have distinct selection patterns and label prevalence. For a known group compute sensitivity among its actual positive cases. A denominator of zero leaves sensitivity undefined. Document sampling weights and deployment limits.

![counts = [3, 1] gives 0.75.](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-2.png)

Follow the input into the calculation. These are fictional confusion counts. Estimating a disparity requires actual denominators, uncertainty and a defensible decision context.

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2-2.py`. [Open the script](examples/30-2-2.py).

```python
counts = [3, 1]
tp,fn=counts
print(tp/(tp+fn) if tp+fn else 'undefined')
```

Expected output

```text
0.75
```

<a id="quiz-30-2-2"></a>

## Practical quiz

> [!TIP]
> Change `counts` to `[1, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2-2.md) · [Fresh retry](practice/30-2-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 6 of 22 in this chapter**
> 📍 Course step 470 of 579 · Current lesson 30.2.2
>
> **[Next → 30.2.3 Bank Marketing Dataset](03-bank-marketing-dataset.md#bank-marketing-dataset)**
>
> [← Previous · 30.2.1 Titanic Dataset](01-titanic-dataset.md#titanic-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2-2)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-2.png)

<!-- learning-navigation: end 30.2.2 bottom -->
