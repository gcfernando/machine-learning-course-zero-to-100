<!-- node-id: 30.6; role: topic -->
# Data Cleaning Practice Datasets
<!-- learning-navigation: start 30.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 20 of 22 in this chapter**
> 📍 Course step 484 of 579 · Current lesson 30.6
>
> **[Next → 30.6.1 Google Play Store Apps Dataset](01-google-play-store-apps-dataset.md#google-play-store-apps-dataset)**
>
> [← Previous · 30.5.1 Customer Segmentation Dataset](../05-unsupervised-learning-datasets/01-customer-segmentation-dataset.md#customer-segmentation-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-6)

<!-- learning-navigation: end 30.6 top -->

**How should an importer account for invalid rows?** Separate accepted, duplicate and quarantined inputs by their stable IDs and original row numbers. Their counts should reconcile to the raw total. An omitted reason makes correction and replay harder. Fit cleaning rules only on permitted training data.

![counts = [7, 5, 1, 1] gives True.](../../assets/figures/30-practice-datasets/06-data-cleaning-practice-datasets/figures/30-6.png)

Follow the input into the calculation. A balanced count is necessary. Also trace example IDs to ensure the correct records entered each bucket.

From the course folder run `python 30-practice-datasets/06-data-cleaning-practice-datasets/examples/30-6.py`. [Open the script](examples/30-6.py).

```python
counts = [7, 5, 1, 1]
raw,accepted,duplicates,rejected=counts
print(raw==accepted+duplicates+rejected)
```

Expected output

```text
True
```

<a id="quiz-30-6"></a>

## Practical quiz

> [!TIP]
> Change `counts` to `[7, 6, 0, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-6.md) · [Fresh retry](practice/30-6.md). Move on when you can justify your output on a new case.

- [30.6.1 Google Play Store Apps Dataset](01-google-play-store-apps-dataset.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 30.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 20 of 22 in this chapter**
> 📍 Course step 484 of 579 · Current lesson 30.6
>
> **[Next → 30.6.1 Google Play Store Apps Dataset](01-google-play-store-apps-dataset.md#google-play-store-apps-dataset)**
>
> [← Previous · 30.5.1 Customer Segmentation Dataset](../05-unsupervised-learning-datasets/01-customer-segmentation-dataset.md#customer-segmentation-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-6)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/06-data-cleaning-practice-datasets/figures/30-6.png)

<!-- learning-navigation: end 30.6 bottom -->
