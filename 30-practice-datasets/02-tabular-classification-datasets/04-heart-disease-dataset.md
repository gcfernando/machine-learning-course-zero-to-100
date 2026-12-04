<!-- node-id: 30.2.4; role: section -->
# Heart Disease Dataset
<!-- learning-navigation: start 30.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 8 of 22 in this chapter**
> 📍 Course step 472 of 579 · Current lesson 30.2.4
>
> **[Next → 30.2.5 Iris Dataset](05-iris-dataset.md#iris-dataset)**
>
> [← Previous · 30.2.3 Bank Marketing Dataset](03-bank-marketing-dataset.md#bank-marketing-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2-4)

<!-- learning-navigation: end 30.2.4 top -->

**What happens to sensitivity when there are few positive cases?** This Heart Disease-style teaching table uses invented aggregate counts. Sensitivity divides correctly identified positive labels by all actual positive labels. Group by patient or site where deployment requires it. Evaluate missingness, label definitions, uncertainty and dataset shift.

![found = 3 gives 0.75.](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-4.png)

Follow the input into the calculation. A one-case change moves sensitivity by 25 percentage points here. This exercise measures a dataset metric and supplies no clinical decision rule.

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2-4.py`. [Open the script](examples/30-2-4.py).

```python
found = 3
positives=4
print(found/positives)
```

Expected output

```text
0.75
```

<a id="quiz-30-2-4"></a>

## Practical quiz

> [!TIP]
> Change `found` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2-4.md) · [Fresh retry](practice/30-2-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 8 of 22 in this chapter**
> 📍 Course step 472 of 579 · Current lesson 30.2.4
>
> **[Next → 30.2.5 Iris Dataset](05-iris-dataset.md#iris-dataset)**
>
> [← Previous · 30.2.3 Bank Marketing Dataset](03-bank-marketing-dataset.md#bank-marketing-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2-4)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-4.png)

<!-- learning-navigation: end 30.2.4 bottom -->
