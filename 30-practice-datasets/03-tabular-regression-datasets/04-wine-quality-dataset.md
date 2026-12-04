<!-- node-id: 30.3.4; role: section -->
# Wine Quality Dataset
<!-- learning-navigation: start 30.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 14 of 22 in this chapter**
> 📍 Course step 478 of 579 · Current lesson 30.3.4
>
> **[Next → 30.4 Image Datasets](../04-image-datasets/README.md#image-datasets)**
>
> [← Previous · 30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-3-4)

<!-- learning-navigation: end 30.3.4 top -->

**What does a one-point wine quality error mean?** Wine Quality labels are sensory scores on an ordered scale. A prediction of six for a seven-point label is one step away. You can compare regression on the numeric scale with an ordinal classification rule. Discuss whether a larger numerical gap means proportionally larger practical cost.

![scores = [6, 7] gives 1 rating steps.](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-4.png)

Follow the input into the calculation. If styles differ by group, preserve style metadata and compare validation errors across them.

From the course folder run `python 30-practice-datasets/03-tabular-regression-datasets/examples/30-3-4.py`. [Open the script](examples/30-3-4.py).

```python
scores = [6, 7]
pred,target=scores
print(abs(pred-target),'rating steps')
```

Expected output

```text
1 rating steps
```

<a id="quiz-30-3-4"></a>

## Practical quiz

> [!TIP]
> Change `scores` to `[4, 7]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-3-4.md) · [Fresh retry](practice/30-3-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 14 of 22 in this chapter**
> 📍 Course step 478 of 579 · Current lesson 30.3.4
>
> **[Next → 30.4 Image Datasets](../04-image-datasets/README.md#image-datasets)**
>
> [← Previous · 30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-3-4)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-4.png)

<!-- learning-navigation: end 30.3.4 bottom -->
