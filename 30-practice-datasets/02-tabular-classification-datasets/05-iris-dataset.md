<!-- node-id: 30.2.5; role: section -->
# Iris Dataset
<!-- learning-navigation: start 30.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 9 of 22 in this chapter**
> 📍 Course step 473 of 579 · Current lesson 30.2.5
>
> **[Next → 30.3 Tabular Regression Datasets](../03-tabular-regression-datasets/README.md#tabular-regression-datasets)**
>
> [← Previous · 30.2.4 Heart Disease Dataset](04-heart-disease-dataset.md#heart-disease-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2-5)

<!-- learning-navigation: end 30.2.5 top -->

**Can a classifier distinguish three flower species?** Iris includes four flower measurements and three species. Compute one input feature in centimetres and classify a held-out flower in the fuller local lab. Keep the final test rows separate from preprocessing and selection. Check errors by species.

![petal_cm = 1.4 gives 14.0 mm.](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-5.png)

Follow the input into the calculation. The classifier expects the same units during training and inference. A tenfold unit change can produce plausible-looking errors.

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2-5.py`. [Open the script](examples/30-2-5.py).

```python
petal_cm = 1.4
print(round(petal_cm*10,1),'mm')
```

Expected output

```text
14.0 mm
```

<a id="quiz-30-2-5"></a>

## Practical quiz

> [!TIP]
> Change `petal_cm` to `4.7`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2-5.md) · [Fresh retry](practice/30-2-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 9 of 22 in this chapter**
> 📍 Course step 473 of 579 · Current lesson 30.2.5
>
> **[Next → 30.3 Tabular Regression Datasets](../03-tabular-regression-datasets/README.md#tabular-regression-datasets)**
>
> [← Previous · 30.2.4 Heart Disease Dataset](04-heart-disease-dataset.md#heart-disease-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2-5)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-5.png)

<!-- learning-navigation: end 30.2.5 bottom -->
