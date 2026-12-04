<!-- node-id: 30.1; role: topic -->
# How to Use These Datasets
<!-- learning-navigation: start 30.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 2 of 22 in this chapter**
> 📍 Course step 466 of 579 · Current lesson 30.1
>
> **[Next → 30.1.1 Specify and Verify a Dataset Card](01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card)**
>
> [← Previous · 30 Practice Datasets](../README.md#practice-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-1)

<!-- learning-navigation: end 30.1 top -->

**What is one observation?** Before choosing a dataset, write down the prediction time, unit, intended decision, source and limitations. A table may have several records for one person, app or property. Splitting rows at random can send nearly identical cases to both train and test.

![ids = ['a', 'a', 'b'] gives 3 rows; 2 entities.](../../assets/figures/30-practice-datasets/01-how-to-use-these-datasets/figures/30-1.png)

Follow the input into the calculation. Explain whether the deployment question concerns new records of observed entities or completely new entities.

From the course folder run `python 30-practice-datasets/01-how-to-use-these-datasets/examples/30-1.py`. [Open the script](examples/30-1.py).

```python
ids = ['a', 'a', 'b']
print(len(ids),'rows;',len(set(ids)),'entities')
```

Expected output

```text
3 rows; 2 entities
```

<a id="quiz-30-1"></a>

## Practical quiz

> [!TIP]
> Change `ids` to `['b', 'c', 'd']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-1.md) · [Fresh retry](practice/30-1.md). Move on when you can justify your output on a new case.

- [30.1.1 Specify and Verify a Dataset Card](01-specify-and-verify-a-dataset-card.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 30.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 2 of 22 in this chapter**
> 📍 Course step 466 of 579 · Current lesson 30.1
>
> **[Next → 30.1.1 Specify and Verify a Dataset Card](01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card)**
>
> [← Previous · 30 Practice Datasets](../README.md#practice-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/01-how-to-use-these-datasets/figures/30-1.png)

<!-- learning-navigation: end 30.1 bottom -->
