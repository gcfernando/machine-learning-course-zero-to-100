<!-- node-id: 15.1.2; role: section -->
# Threshold-Independent Metrics
<!-- learning-navigation: start 15.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 4 of 22 in this chapter**
> 📍 Course step 279 of 579 · Current lesson 15.1.2
>
> **[Next → 15.1.3 Probability Calibration](03-probability-calibration.md#probability-calibration)**
>
> [← Previous · 15.1.1 Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1-2)

<!-- learning-navigation: end 15.1.2 top -->

**What does the position of the first relevant case tell us?** Sort scored cases from highest to lowest. When there is one positive, average precision equals precision at its rank. The negative at rank one harms AP even if a later threshold recovers the positive. [Compare AP with trapezoidal area](../../projects/pre-call/model.md) for a tie-aware library example.

![rank = 2 gives 0.5.](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-2.png)

Follow the input into the calculation. Moving the positive lower reduces early precision. ROC AUC asks about positive-negative pairs, a different comparison.

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1-2.py`. [Open the script](examples/15-1-2.py).

```python
rank = 2
print(round(1/rank,3))
```

Expected output

```text
0.5
```

<a id="quiz-15-1-2"></a>

## Practical quiz

> [!TIP]
> Change `rank` to `1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1-2.md) · [Fresh retry](practice/15-1-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 4 of 22 in this chapter**
> 📍 Course step 279 of 579 · Current lesson 15.1.2
>
> **[Next → 15.1.3 Probability Calibration](03-probability-calibration.md#probability-calibration)**
>
> [← Previous · 15.1.1 Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1-2)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-2.png)

<!-- learning-navigation: end 15.1.2 bottom -->
