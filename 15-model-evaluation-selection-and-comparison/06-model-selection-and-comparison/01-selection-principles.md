<!-- node-id: 15.6.1; role: section -->
# Selection Principles
<!-- learning-navigation: start 15.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 16 of 22 in this chapter**
> 📍 Course step 291 of 579 · Current lesson 15.6.1
>
> **[Next → 15.6.2 Statistical Comparison](02-statistical-comparison.md#statistical-comparison)**
>
> [← Previous · 15.6 Model Selection and Comparison](README.md#model-selection-and-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-6-1)

<!-- learning-navigation: end 15.6.1 top -->

**When would you keep a simpler model?** The baseline costs five minutes of error per case. Deployment requires at least a one-minute reduction to justify additional processing. Ties at the minimum qualify under the predeclared rule.

![candidate = 4.0 gives True.](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-1.png)

Follow the input into the calculation. Selecting this requirement after seeing final results would compromise the holdout.

From the course folder run `python 15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/examples/15-6-1.py`. [Open the script](examples/15-6-1.py).

```python
candidate = 4.0
print(5-candidate>=1)
```

Expected output

```text
True
```

<a id="quiz-15-6-1"></a>

## Practical quiz

> [!TIP]
> Change `candidate` to `4.3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-6-1.md) · [Fresh retry](practice/15-6-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 16 of 22 in this chapter**
> 📍 Course step 291 of 579 · Current lesson 15.6.1
>
> **[Next → 15.6.2 Statistical Comparison](02-statistical-comparison.md#statistical-comparison)**
>
> [← Previous · 15.6 Model Selection and Comparison](README.md#model-selection-and-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-6-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-1.png)

<!-- learning-navigation: end 15.6.1 bottom -->
