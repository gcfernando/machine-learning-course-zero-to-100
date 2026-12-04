<!-- node-id: 15.1.1; role: section -->
# Confusion-Matrix-Based Metrics
<!-- learning-navigation: start 15.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 3 of 22 in this chapter**
> 📍 Course step 278 of 579 · Current lesson 15.1.1
>
> **[Next → 15.1.2 Threshold-Independent Metrics](02-threshold-independent-metrics.md#threshold-independent-metrics)**
>
> [← Previous · 15.1 Classification Metrics](README.md#classification-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1-1)

<!-- learning-navigation: end 15.1.1 top -->

**How many alerts were useful?** Catch three late orders, flag one on-time order and miss two late ones. Precision divides useful alerts by all alerts. Recall divides caught late orders by all late orders. A missing denominator has no defined ratio.

![counts = [3, 1, 2] gives 0.75 0.6.](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-1.png)

Follow the input into the calculation. Neither formula uses the number of correctly ignored on-time orders.

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1-1.py`. [Open the script](examples/15-1-1.py).

```python
counts = [3, 1, 2]
tp,fp,fn=counts
print(round(tp/(tp+fp),2) if tp+fp else None,round(tp/(tp+fn),2) if tp+fn else None)
```

Expected output

```text
0.75 0.6
```

<a id="quiz-15-1-1"></a>

## Practical quiz

> [!TIP]
> Change `counts` to `[2, 2, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1-1.md) · [Fresh retry](practice/15-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

> [!TIP]
> [Calculate the full matrix, balanced accuracy, F scores, MCC and kappa](../metric-contract-lab.md#binary-decisions-and-their-denominators).
<!-- learning-navigation: start 15.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 3 of 22 in this chapter**
> 📍 Course step 278 of 579 · Current lesson 15.1.1
>
> **[Next → 15.1.2 Threshold-Independent Metrics](02-threshold-independent-metrics.md#threshold-independent-metrics)**
>
> [← Previous · 15.1 Classification Metrics](README.md#classification-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-1.png)

<!-- learning-navigation: end 15.1.1 bottom -->
