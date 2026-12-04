<!-- node-id: 30.5; role: topic -->
# Unsupervised Learning Datasets
<!-- learning-navigation: start 30.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 18 of 22 in this chapter**
> 📍 Course step 482 of 579 · Current lesson 30.5
>
> **[Next → 30.5.1 Customer Segmentation Dataset](01-customer-segmentation-dataset.md#customer-segmentation-dataset)**
>
> [← Previous · 30.4.2 Fashion-MNIST](../04-image-datasets/02-fashion-mnist.md#fashion-mnist)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-5)

<!-- learning-navigation: end 30.5 top -->

**How do we inspect clusters without ground-truth labels?** A grouping algorithm returns assignments. Compute segment sizes and compare them across resamples, features and scales. A segment that is unstable may be unhelpful even when an internal score looks favorable.

![labels = [0, 1, 1, 0] gives [2, 2].](../../assets/figures/30-practice-datasets/05-unsupervised-learning-datasets/figures/30-5.png)

Follow the input into the calculation. Cluster numbers are arbitrary identifiers. Compare memberships or use a label-invariant measure across runs.

From the course folder run `python 30-practice-datasets/05-unsupervised-learning-datasets/examples/30-5.py`. [Open the script](examples/30-5.py).

```python
labels = [0, 1, 1, 0]
from collections import Counter
print(sorted(Counter(labels).values()))
```

Expected output

```text
[2, 2]
```

<a id="quiz-30-5"></a>

## Practical quiz

> [!TIP]
> Change `labels` to `[1, 1, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-5.md) · [Fresh retry](practice/30-5.md). Move on when you can justify your output on a new case.

- [30.5.1 Customer Segmentation Dataset](01-customer-segmentation-dataset.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 30.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 18 of 22 in this chapter**
> 📍 Course step 482 of 579 · Current lesson 30.5
>
> **[Next → 30.5.1 Customer Segmentation Dataset](01-customer-segmentation-dataset.md#customer-segmentation-dataset)**
>
> [← Previous · 30.4.2 Fashion-MNIST](../04-image-datasets/02-fashion-mnist.md#fashion-mnist)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-5)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/05-unsupervised-learning-datasets/figures/30-5.png)

<!-- learning-navigation: end 30.5 bottom -->
