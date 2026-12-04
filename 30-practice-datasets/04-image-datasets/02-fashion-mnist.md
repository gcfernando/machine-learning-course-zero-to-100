<!-- node-id: 30.4.2; role: section -->
# Fashion-MNIST
<!-- learning-navigation: start 30.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 17 of 22 in this chapter**
> 📍 Course step 481 of 579 · Current lesson 30.4.2
>
> **[Next → 30.5 Unsupervised Learning Datasets](../05-unsupervised-learning-datasets/README.md#unsupervised-learning-datasets)**
>
> [← Previous · 30.4.1 MNIST Dataset](01-mnist-dataset.md#mnist-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-4-2)

<!-- learning-navigation: end 30.4.2 top -->

**Which clothing classes are confused?** Fashion-MNIST uses clothing labels with the same 28 by 28 grayscale representation as digit MNIST. The task changes even when dimensions match. Read one row of a confusion matrix as counts for a fixed true class across predicted classes.

![row = [8, 2, 0] gives 0.8.](../../assets/figures/30-practice-datasets/04-image-datasets/figures/30-4-2.png)

Follow the input into the calculation. Here the true class is column zero. Examine examples from the off-diagonal cells to explain common visual ambiguities.

From the course folder run `python 30-practice-datasets/04-image-datasets/examples/30-4-2.py`. [Open the script](examples/30-4-2.py).

```python
row = [8, 2, 0]
print(round(row[0]/sum(row),2))
```

Expected output

```text
0.8
```

<a id="quiz-30-4-2"></a>

## Practical quiz

> [!TIP]
> Change `row` to `[4, 5, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-4-2.md) · [Fresh retry](practice/30-4-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 17 of 22 in this chapter**
> 📍 Course step 481 of 579 · Current lesson 30.4.2
>
> **[Next → 30.5 Unsupervised Learning Datasets](../05-unsupervised-learning-datasets/README.md#unsupervised-learning-datasets)**
>
> [← Previous · 30.4.1 MNIST Dataset](01-mnist-dataset.md#mnist-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-4-2)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/04-image-datasets/figures/30-4-2.png)

<!-- learning-navigation: end 30.4.2 bottom -->
