<!-- node-id: 15.1.6; role: section -->
# Evaluate a Policy That Sends Some Cases to People
<!-- learning-navigation: start 15.1.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 8 of 22 in this chapter**
> 📍 Course step 283 of 579 · Current lesson 15.1.6
>
> **[Next → 15.2 Regression Metrics](../02-regression-metrics/README.md#regression-metrics)**
>
> [← Previous · 15.1.5 Measure Calibration and Choose a Decision](05-measure-calibration-and-choose-a-decision.md#measure-calibration-and-choose-a-decision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1-6)

<!-- learning-navigation: end 15.1.6 top -->

**How should an unresolved review enter the report?** Twelve decisions include eight automated and four queued. One automated decision was wrong. Three reviews resolve with one further error; one remains pending. Automated coverage is 8/12 and automatic error is 1/8. Count resolved decisions only when computing the known error rate.

![resolved_reviews = 3 gives 11 1 0.182.](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-6.png)

Follow the input into the calculation. These cases fix known errors at two while varying resolved reviews. Queue overflow and pending cases require separate accounting. Run the pre-call audit for the full fixture.

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1-6.py`. [Open the script](examples/15-1-6.py).

```python
resolved_reviews = 3
automated=8
resolved=automated+resolved_reviews
print(resolved,12-resolved,round(2/resolved,3))
```

Expected output

```text
11 1 0.182
```

<a id="quiz-15-1-6"></a>

## Practical quiz

> [!TIP]
> Change `resolved_reviews` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1-6.md) · [Fresh retry](practice/15-1-6.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.1.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 8 of 22 in this chapter**
> 📍 Course step 283 of 579 · Current lesson 15.1.6
>
> **[Next → 15.2 Regression Metrics](../02-regression-metrics/README.md#regression-metrics)**
>
> [← Previous · 15.1.5 Measure Calibration and Choose a Decision](05-measure-calibration-and-choose-a-decision.md#measure-calibration-and-choose-a-decision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1-6)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-6.png)

<!-- learning-navigation: end 15.1.6 bottom -->
