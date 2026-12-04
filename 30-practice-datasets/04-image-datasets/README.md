<!-- node-id: 30.4; role: topic -->
# Image Datasets
<!-- learning-navigation: start 30.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 15 of 22 in this chapter**
> 📍 Course step 479 of 579 · Current lesson 30.4
>
> **[Next → 30.4.1 MNIST Dataset](01-mnist-dataset.md#mnist-dataset)**
>
> [← Previous · 30.3.4 Wine Quality Dataset](../03-tabular-regression-datasets/04-wine-quality-dataset.md#wine-quality-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-4)

<!-- learning-navigation: end 30.4 top -->

**What does scaling a grayscale pixel do?** An 8-bit intensity ranges from 0 to 255. Dividing by 255 places the value in [0,1]. Converting shape from rows and columns to a vector is a separate operation. Keep image-level train/test separation before learning normalization parameters.

![pixel = 255 gives 1.0.](../../assets/figures/30-practice-datasets/04-image-datasets/figures/30-4.png)

Follow the input into the calculation. The scaled intensity still belongs to the same pixel. Flattening changes indexing and can hide spatial relationships.

From the course folder run `python 30-practice-datasets/04-image-datasets/examples/30-4.py`. [Open the script](examples/30-4.py).

```python
pixel = 255
print(round(pixel/255,3))
```

Expected output

```text
1.0
```

<a id="quiz-30-4"></a>

## Practical quiz

> [!TIP]
> Change `pixel` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-4.md) · [Fresh retry](practice/30-4.md). Move on when you can justify your output on a new case.

- [30.4.1 MNIST Dataset](01-mnist-dataset.md)
- [30.4.2 Fashion-MNIST](02-fashion-mnist.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 30.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 15 of 22 in this chapter**
> 📍 Course step 479 of 579 · Current lesson 30.4
>
> **[Next → 30.4.1 MNIST Dataset](01-mnist-dataset.md#mnist-dataset)**
>
> [← Previous · 30.3.4 Wine Quality Dataset](../03-tabular-regression-datasets/04-wine-quality-dataset.md#wine-quality-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-4)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/04-image-datasets/figures/30-4.png)

<!-- learning-navigation: end 30.4 bottom -->
