<!-- node-id: 30.2.1; role: section -->
# Titanic Dataset
<!-- learning-navigation: start 30.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 5 of 22 in this chapter**
> 📍 Course step 469 of 579 · Current lesson 30.2.1
>
> **[Next → 30.2.2 UCI Adult Income Dataset](02-uci-adult-income-dataset.md#uci-adult-income-dataset)**
>
> [← Previous · 30.2 Tabular Classification Datasets](README.md#tabular-classification-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2-1)

<!-- learning-navigation: end 30.2.1 top -->

**Could passengers from one booking appear on both sides?** In a Titanic-style exercise several passengers share a ticket. If the goal is prediction for a new traveling group, use group-disjoint partitions. The historical survival label is a classification target. Inspect missing ages and cabins using training rows before imputing.

![tickets = ['T1', 'T3'] gives ['T1'].](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-1.png)

Follow the input into the calculation. The fabricated ticket IDs demonstrate a split risk. Historical passenger records do not represent today's passenger population.

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2-1.py`. [Open the script](examples/30-2-1.py).

```python
tickets = ['T1', 'T3']
train={'T1','T2'}
print(sorted(train.intersection(tickets)))
```

Expected output

```text
['T1']
```

<a id="quiz-30-2-1"></a>

## Practical quiz

> [!TIP]
> Change `tickets` to `['T2']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2-1.md) · [Fresh retry](practice/30-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 5 of 22 in this chapter**
> 📍 Course step 469 of 579 · Current lesson 30.2.1
>
> **[Next → 30.2.2 UCI Adult Income Dataset](02-uci-adult-income-dataset.md#uci-adult-income-dataset)**
>
> [← Previous · 30.2 Tabular Classification Datasets](README.md#tabular-classification-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-1.png)

<!-- learning-navigation: end 30.2.1 bottom -->
