<!-- node-id: 15.6; role: topic -->
# Model Selection and Comparison
<!-- learning-navigation: start 15.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 15 of 22 in this chapter**
> 📍 Course step 290 of 579 · Current lesson 15.6
>
> **[Next → 15.6.1 Selection Principles](01-selection-principles.md#selection-principles)**
>
> [← Previous · 15.5 Error Analysis](../05-error-analysis/README.md#error-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-6)

<!-- learning-navigation: end 15.6 top -->

**Choose with a development scorecard** Lower error is better. Compare paired errors on the same development cases. Freeze candidates, ties and practical improvement before opening final outcomes. Picking the smallest number from many noisy evaluations can select luck.

![candidate_error = 4 gives 1.](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6.png)

Follow the input into the calculation. A positive difference favors the candidate. Verify uncertainty, runtime and deployment cost.

From the course folder run `python 15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/examples/15-6.py`. [Open the script](examples/15-6.py).

```python
candidate_error = 4
baseline_error=5
print(baseline_error-candidate_error)
```

Expected output

```text
1
```

<a id="quiz-15-6"></a>

## Practical quiz

> [!TIP]
> Change `candidate_error` to `6`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-6.md) · [Fresh retry](practice/15-6.md). Move on when you can justify your output on a new case.

- [15.6.1 Selection Principles](01-selection-principles.md)
- [15.6.2 Statistical Comparison](02-statistical-comparison.md)
- [15.6.3 Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md)
- [15.6.4 Compare Paired Results and Practical Effects](04-compare-paired-results-and-practical-effects.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 15.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 15 of 22 in this chapter**
> 📍 Course step 290 of 579 · Current lesson 15.6
>
> **[Next → 15.6.1 Selection Principles](01-selection-principles.md#selection-principles)**
>
> [← Previous · 15.5 Error Analysis](../05-error-analysis/README.md#error-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-6)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6.png)

<!-- learning-navigation: end 15.6 bottom -->
