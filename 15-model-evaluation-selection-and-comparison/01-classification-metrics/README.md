<!-- node-id: 15.1; role: topic -->
# Classification Metrics
<!-- learning-navigation: start 15.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 2 of 22 in this chapter**
> 📍 Course step 277 of 579 · Current lesson 15.1
>
> **[Next → 15.1.1 Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics)**
>
> [← Previous · 15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1)

<!-- learning-navigation: end 15.1 top -->

**Which outcome counts as positive?** In this alert task a late order is positive. Each 1 in the outcome list is one late order. Report its frequency before choosing a comparator. Predicting on time for everyone can appear accurate when few orders arrive late.

![labels = [0, 0, 0, 1] gives 0.25.](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1.png)

Follow the input into the calculation. The denominator is all orders with observed mature outcomes.

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1.py`. [Open the script](examples/15-1.py).

```python
labels = [0, 0, 0, 1]
print(sum(labels)/len(labels))
```

Expected output

```text
0.25
```

<a id="quiz-15-1"></a>

## Practical quiz

> [!TIP]
> Change `labels` to `[1, 1, 0, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1.md) · [Fresh retry](practice/15-1.md). Move on when you can justify your output on a new case.

- [15.1.1 Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md)
- [15.1.2 Threshold-Independent Metrics](02-threshold-independent-metrics.md)
- [15.1.3 Probability Calibration](03-probability-calibration.md)
- [15.1.4 Decision Thresholds](04-decision-thresholds.md)
- [15.1.5 Measure Calibration and Choose a Decision](05-measure-calibration-and-choose-a-decision.md)
- [15.1.6 Evaluate a Policy That Sends Some Cases to People](06-evaluate-a-policy-that-sends-some-cases-to-people.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 15.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 2 of 22 in this chapter**
> 📍 Course step 277 of 579 · Current lesson 15.1
>
> **[Next → 15.1.1 Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics)**
>
> [← Previous · 15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1.png)

<!-- learning-navigation: end 15.1 bottom -->
