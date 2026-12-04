<!-- node-id: 15.5; role: topic -->
# Error Analysis
<!-- learning-navigation: start 15.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 14 of 22 in this chapter**
> 📍 Course step 289 of 579 · Current lesson 15.5
>
> **[Next → 15.6 Model Selection and Comparison](../06-model-selection-and-comparison/README.md#model-selection-and-comparison)**
>
> [← Previous · 15.4 Visualization for Model Evaluation](../04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-5)

<!-- learning-navigation: end 15.5 top -->

**Which slice deserves investigation?** Two depots have equal counts of two errors, but only four orders come from the first and twenty from the second. Compare within-slice rates using their own denominators. Small samples and repeated customers make rates noisy.

![n = 4 gives 0.5.](../../assets/figures/15-model-evaluation-selection-and-comparison/05-error-analysis/figures/15-5.png)

Follow the input into the calculation. Review raw cases and data collection before attributing the difference to the model.

From the course folder run `python 15-model-evaluation-selection-and-comparison/05-error-analysis/examples/15-5.py`. [Open the script](examples/15-5.py).

```python
n = 4
print(2/n)
```

Expected output

```text
0.5
```

<a id="quiz-15-5"></a>

## Practical quiz

> [!TIP]
> Change `n` to `20`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-5.md) · [Fresh retry](practice/15-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 15.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 14 of 22 in this chapter**
> 📍 Course step 289 of 579 · Current lesson 15.5
>
> **[Next → 15.6 Model Selection and Comparison](../06-model-selection-and-comparison/README.md#model-selection-and-comparison)**
>
> [← Previous · 15.4 Visualization for Model Evaluation](../04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-5)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/05-error-analysis/figures/15-5.png)

<!-- learning-navigation: end 15.5 bottom -->
