<!-- node-id: 15.2.1; role: section -->
# Check Regression Metric Edge Cases
<!-- learning-navigation: start 15.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 10 of 22 in this chapter**
> 📍 Course step 285 of 579 · Current lesson 15.2.1
>
> **[Next → 15.3 Metrics for Other Tasks](../03-metrics-for-other-tasks/README.md#metrics-for-other-tasks)**
>
> [← Previous · 15.2 Regression Metrics](README.md#regression-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-2-1)

<!-- learning-navigation: end 15.2.1 top -->

**What if all observed targets are identical?** R squared compares squared error with variation around the observed mean. Three identical observations leave zero baseline variation. Report the undefined or nonfinite value explicitly alongside a metric with meaningful units. Scikit-learn offers a finite-value substitution; the linked project tests both behavior and assumptions.

![pred = [3, 3, 3] gives 0.0.](../../assets/figures/15-model-evaluation-selection-and-comparison/02-regression-metrics/figures/15-2-1.png)

Follow the input into the calculation. A finite mean absolute error can describe this data even when the ordinary R-squared denominator vanishes.

From the course folder run `python 15-model-evaluation-selection-and-comparison/02-regression-metrics/examples/15-2-1.py`. [Open the script](examples/15-2-1.py).

```python
pred = [3, 3, 3]
truth=[3,3,3]
print(round(sum(abs(a-b) for a,b in zip(truth,pred))/3,3))
```

Expected output

```text
0.0
```

<a id="quiz-15-2-1"></a>

## Practical quiz

> [!TIP]
> Change `pred` to `[2, 3, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-2-1.md) · [Fresh retry](practice/15-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 10 of 22 in this chapter**
> 📍 Course step 285 of 579 · Current lesson 15.2.1
>
> **[Next → 15.3 Metrics for Other Tasks](../03-metrics-for-other-tasks/README.md#metrics-for-other-tasks)**
>
> [← Previous · 15.2 Regression Metrics](README.md#regression-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-2-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/02-regression-metrics/figures/15-2-1.png)

<!-- learning-navigation: end 15.2.1 bottom -->
