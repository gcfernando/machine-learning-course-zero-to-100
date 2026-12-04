<!-- node-id: 15.1.3; role: section -->
# Probability Calibration
<!-- learning-navigation: start 15.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 5 of 22 in this chapter**
> 📍 Course step 280 of 579 · Current lesson 15.1.3
>
> **[Next → 15.1.4 Decision Thresholds](04-decision-thresholds.md#decision-thresholds)**
>
> [← Previous · 15.1.2 Threshold-Independent Metrics](02-threshold-independent-metrics.md#threshold-independent-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1-3)

<!-- learning-navigation: end 15.1.3 top -->

**Are probabilities reliable within a score group?** Four orders receive probability 0.25. One later arrives late. The group's observed event frequency matches the prediction. Reliability over many score groups also requires counts and uncertainty; a four-order bin is weak evidence.

![late = 1 gives 0.25 0.0.](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-3.png)

Follow the input into the calculation. Subtract predicted probability from observed frequency. A positive gap means the group was underpredicted.

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1-3.py`. [Open the script](examples/15-1-3.py).

```python
late = 1
print(late/4, late/4-.25)
```

Expected output

```text
0.25 0.0
```

<a id="quiz-15-1-3"></a>

## Practical quiz

> [!TIP]
> Change `late` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1-3.md) · [Fresh retry](practice/15-1-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 5 of 22 in this chapter**
> 📍 Course step 280 of 579 · Current lesson 15.1.3
>
> **[Next → 15.1.4 Decision Thresholds](04-decision-thresholds.md#decision-thresholds)**
>
> [← Previous · 15.1.2 Threshold-Independent Metrics](02-threshold-independent-metrics.md#threshold-independent-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1-3)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-3.png)

<!-- learning-navigation: end 15.1.3 bottom -->
