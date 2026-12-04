<!-- node-id: 30.2; role: topic -->
# Tabular Classification Datasets
<!-- learning-navigation: start 30.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 4 of 22 in this chapter**
> 📍 Course step 468 of 579 · Current lesson 30.2
>
> **[Next → 30.2.1 Titanic Dataset](01-titanic-dataset.md#titanic-dataset)**
>
> [← Previous · 30.1.1 Specify and Verify a Dataset Card](../01-how-to-use-these-datasets/01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2)

<!-- learning-navigation: end 30.2 top -->

**Is accuracy enough when a class is rare?** On a synthetic case-management table a constant negative classifier can be highly accurate while missing every positive. Count the class supports before choosing a score. Log the costs of misses and false alarms and preserve an evaluation cohort.

![classes = [0, 0, 0, 1] gives 0.75.](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2.png)

Follow the input into the calculation. An evaluation cohort without positives cannot estimate sensitivity for the positive class.

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2.py`. [Open the script](examples/30-2.py).

```python
classes = [0, 0, 0, 1]
print(classes.count(0)/len(classes))
```

Expected output

```text
0.75
```

<a id="quiz-30-2"></a>

## Practical quiz

> [!TIP]
> Change `classes` to `[0, 1, 1, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2.md) · [Fresh retry](practice/30-2.md). Move on when you can justify your output on a new case.

- [30.2.1 Titanic Dataset](01-titanic-dataset.md)
- [30.2.2 UCI Adult Income Dataset](02-uci-adult-income-dataset.md)
- [30.2.3 Bank Marketing Dataset](03-bank-marketing-dataset.md)
- [30.2.4 Heart Disease Dataset](04-heart-disease-dataset.md)
- [30.2.5 Iris Dataset](05-iris-dataset.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 30.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 4 of 22 in this chapter**
> 📍 Course step 468 of 579 · Current lesson 30.2
>
> **[Next → 30.2.1 Titanic Dataset](01-titanic-dataset.md#titanic-dataset)**
>
> [← Previous · 30.1.1 Specify and Verify a Dataset Card](../01-how-to-use-these-datasets/01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2.png)

<!-- learning-navigation: end 30.2 bottom -->
