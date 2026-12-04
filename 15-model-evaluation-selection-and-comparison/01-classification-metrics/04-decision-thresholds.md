<!-- node-id: 15.1.4; role: section -->
# Decision Thresholds
<!-- learning-navigation: start 15.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 6 of 22 in this chapter**
> 📍 Course step 281 of 579 · Current lesson 15.1.4
>
> **[Next → 15.1.5 Measure Calibration and Choose a Decision](05-measure-calibration-and-choose-a-decision.md#measure-calibration-and-choose-a-decision)**
>
> [← Previous · 15.1.3 Probability Calibration](03-probability-calibration.md#probability-calibration)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1-4)

<!-- learning-navigation: end 15.1.4 top -->

**What happens at the decision boundary?** Three risk scores are 0.2, 0.5 and 0.8. The policy sends an alert for a score at least the threshold. Ties are included, which can increase workload suddenly. Choose the rule from development data.

![threshold = 0.5 gives [1, 2].](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-4.png)

Follow the input into the calculation. Positions start at zero. Inspect borderline alerts and available capacity before freezing the cutoff.

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1-4.py`. [Open the script](examples/15-1-4.py).

```python
threshold = 0.5
scores=[.2,.5,.8]
print([i for i,p in enumerate(scores) if p>=threshold])
```

Expected output

```text
[1, 2]
```

<a id="quiz-15-1-4"></a>

## Practical quiz

> [!TIP]
> Change `threshold` to `0.51`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1-4.md) · [Fresh retry](practice/15-1-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 6 of 22 in this chapter**
> 📍 Course step 281 of 579 · Current lesson 15.1.4
>
> **[Next → 15.1.5 Measure Calibration and Choose a Decision](05-measure-calibration-and-choose-a-decision.md#measure-calibration-and-choose-a-decision)**
>
> [← Previous · 15.1.3 Probability Calibration](03-probability-calibration.md#probability-calibration)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1-4)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-4.png)

<!-- learning-navigation: end 15.1.4 bottom -->
