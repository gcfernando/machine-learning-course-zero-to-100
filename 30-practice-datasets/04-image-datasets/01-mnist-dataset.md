<!-- node-id: 30.4.1; role: section -->
# MNIST Dataset
<!-- learning-navigation: start 30.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 16 of 22 in this chapter**
> 📍 Course step 480 of 579 · Current lesson 30.4.1
>
> **[Next → 30.4.2 Fashion-MNIST](02-fashion-mnist.md#fashion-mnist)**
>
> [← Previous · 30.4 Image Datasets](README.md#image-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-4-1)

<!-- learning-navigation: end 30.4.1 top -->

**How large is a flattened digit image?** An MNIST digit sample occupies a 28 by 28 grayscale grid. Flattening yields one sequence of values. This toy calculation counts scalar features and leaves recorded intensities unchanged. Respect the published evaluation split and make augmentation training-only.

![side = 28 gives 784 features.](../../assets/figures/30-practice-datasets/04-image-datasets/figures/30-4-1.png)

Follow the input into the calculation. Resizing changes the grid dimensions. Flattening alone preserves its element count.

From the course folder run `python 30-practice-datasets/04-image-datasets/examples/30-4-1.py`. [Open the script](examples/30-4-1.py).

```python
side = 28
print(side*side,'features')
```

Expected output

```text
784 features
```

<a id="quiz-30-4-1"></a>

## Practical quiz

> [!TIP]
> Change `side` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-4-1.md) · [Fresh retry](practice/30-4-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 16 of 22 in this chapter**
> 📍 Course step 480 of 579 · Current lesson 30.4.1
>
> **[Next → 30.4.2 Fashion-MNIST](02-fashion-mnist.md#fashion-mnist)**
>
> [← Previous · 30.4 Image Datasets](README.md#image-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-4-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/04-image-datasets/figures/30-4-1.png)

<!-- learning-navigation: end 30.4.1 bottom -->
