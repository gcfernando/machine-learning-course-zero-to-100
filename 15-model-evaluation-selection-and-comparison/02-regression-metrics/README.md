<!-- node-id: 15.2; role: topic -->
# Regression Metrics
<!-- learning-navigation: start 15.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 9 of 22 in this chapter**
> 📍 Course step 284 of 579 · Current lesson 15.2
>
> **[Next → 15.2.1 Check Regression Metric Edge Cases](01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases)**
>
> [← Previous · 15.1.6 Evaluate a Policy That Sends Some Cases to People](../01-classification-metrics/06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-2)

<!-- learning-navigation: end 15.2 top -->

**How big are the forecast mistakes?** Errors in minutes are predicted minus observed. Taking absolute values before averaging prevents a two-minute early forecast from cancelling a two-minute late one. The result retains units of minutes.

![errors = [-2, 2, 5] gives 3.0.](../../assets/figures/15-model-evaluation-selection-and-comparison/02-regression-metrics/figures/15-2.png)

Follow the input into the calculation. Squaring first instead makes larger errors count disproportionately; take the square root to return to minutes.

From the course folder run `python 15-model-evaluation-selection-and-comparison/02-regression-metrics/examples/15-2.py`. [Open the script](examples/15-2.py).

```python
errors = [-2, 2, 5]
print(sum(abs(e) for e in errors)/len(errors))
```

Expected output

```text
3.0
```

<a id="quiz-15-2"></a>

## Practical quiz

> [!TIP]
> Change `errors` to `[-3, 0, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-2.md) · [Fresh retry](practice/15-2.md). Move on when you can justify your output on a new case.

- [15.2.1 Check Regression Metric Edge Cases](01-check-regression-metric-edge-cases.md)

[Chapter](../README.md) · [Home](../../README.md)

> [!TIP]
> [Calculate squared, percentage and R-squared metrics with their edge cases](../metric-contract-lab.md#numeric-prediction-and-regression-edge-cases).
<!-- learning-navigation: start 15.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 9 of 22 in this chapter**
> 📍 Course step 284 of 579 · Current lesson 15.2
>
> **[Next → 15.2.1 Check Regression Metric Edge Cases](01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases)**
>
> [← Previous · 15.1.6 Evaluate a Policy That Sends Some Cases to People](../01-classification-metrics/06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-2)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/02-regression-metrics/figures/15-2.png)

<!-- learning-navigation: end 15.2 bottom -->
