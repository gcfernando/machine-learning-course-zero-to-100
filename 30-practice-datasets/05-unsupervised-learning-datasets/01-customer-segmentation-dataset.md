<!-- node-id: 30.5.1; role: section -->
# Customer Segmentation Dataset
<!-- learning-navigation: start 30.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 19 of 22 in this chapter**
> 📍 Course step 483 of 579 · Current lesson 30.5.1
>
> **[Next → 30.6 Data Cleaning Practice Datasets](../06-data-cleaning-practice-datasets/README.md#data-cleaning-practice-datasets)**
>
> [← Previous · 30.5 Unsupervised Learning Datasets](README.md#unsupervised-learning-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-5-1)

<!-- learning-navigation: end 30.5.1 top -->

**What happens if spending dominates the distance?** For synthetic customer segments, annual spending and visit counts have different units. An unscaled Euclidean distance can be dominated by spending. Scale with training statistics and discuss which behavioral differences the resulting metric emphasizes.

![spend_diff = 100 gives 1.414.](../../assets/figures/30-practice-datasets/05-unsupervised-learning-datasets/figures/30-5-1.png)

Follow the input into the calculation. A spending difference of 100 and two visits each contribute one squared unit under these assumed scales.

From the course folder run `python 30-practice-datasets/05-unsupervised-learning-datasets/examples/30-5-1.py`. [Open the script](examples/30-5-1.py).

```python
spend_diff = 100
visit_diff=2
print(round(((spend_diff/100)**2+(visit_diff/2)**2)**.5,3))
```

Expected output

```text
1.414
```

<a id="quiz-30-5-1"></a>

## Practical quiz

> [!TIP]
> Change `spend_diff` to `20`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-5-1.md) · [Fresh retry](practice/30-5-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 19 of 22 in this chapter**
> 📍 Course step 483 of 579 · Current lesson 30.5.1
>
> **[Next → 30.6 Data Cleaning Practice Datasets](../06-data-cleaning-practice-datasets/README.md#data-cleaning-practice-datasets)**
>
> [← Previous · 30.5 Unsupervised Learning Datasets](README.md#unsupervised-learning-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-5-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/05-unsupervised-learning-datasets/figures/30-5-1.png)

<!-- learning-navigation: end 30.5.1 bottom -->
