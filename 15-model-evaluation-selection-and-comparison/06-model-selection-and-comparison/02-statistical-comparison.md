<!-- node-id: 15.6.2; role: section -->
# Statistical Comparison
<!-- learning-navigation: start 15.6.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 17 of 22 in this chapter**
> 📍 Course step 292 of 579 · Current lesson 15.6.2
>
> **[Next → 15.6.3 Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md#information-criteria-statistical-models)**
>
> [← Previous · 15.6.1 Selection Principles](01-selection-principles.md#selection-principles)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-6-2)

<!-- learning-navigation: end 15.6.2 top -->

**Why pair results on the same cases?** Subtract each candidate error from its baseline error on the identical order. The differences remove some order-level variation. Randomization or bootstrap should respect dependent units; overlapping folds are not independent replicates.

![differences = [1, -1, 3] gives 1.](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-2.png)

Follow the input into the calculation. A zero average can hide large opposing changes. Keep the paired distribution and sample size.

From the course folder run `python 15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/examples/15-6-2.py`. [Open the script](examples/15-6-2.py).

```python
differences = [1, -1, 3]
from statistics import mean
print(mean(differences))
```

Expected output

```text
1
```

<a id="quiz-15-6-2"></a>

## Practical quiz

> [!TIP]
> Change `differences` to `[0, 0, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-6-2.md) · [Fresh retry](practice/15-6-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.6.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 17 of 22 in this chapter**
> 📍 Course step 292 of 579 · Current lesson 15.6.2
>
> **[Next → 15.6.3 Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md#information-criteria-statistical-models)**
>
> [← Previous · 15.6.1 Selection Principles](01-selection-principles.md#selection-principles)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-6-2)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-2.png)

<!-- learning-navigation: end 15.6.2 bottom -->
