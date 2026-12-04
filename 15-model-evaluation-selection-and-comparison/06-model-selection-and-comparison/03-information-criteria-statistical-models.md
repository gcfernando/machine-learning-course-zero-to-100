<!-- node-id: 15.6.3; role: section -->
# Information Criteria (Statistical Models)
<!-- learning-navigation: start 15.6.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 18 of 22 in this chapter**
> 📍 Course step 293 of 579 · Current lesson 15.6.3
>
> **[Next → 15.6.4 Compare Paired Results and Practical Effects](04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects)**
>
> [← Previous · 15.6.2 Statistical Comparison](02-statistical-comparison.md#statistical-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-6-3)

<!-- learning-navigation: end 15.6.3 top -->

**Does a better fit justify more parameters?** For models fitted to the same observations under comparable likelihoods, AIC equals twice the parameter count minus twice the maximized log likelihood. With log likelihood −10 and two parameters it is 24. A smaller value is favored within the comparison.

![parameters = 2 gives 24.](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-3.png)

Follow the input into the calculation. At equal likelihood extra parameters add penalty. BIC uses log of the sample size in place of two for its penalty factor.

From the course folder run `python 15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/examples/15-6-3.py`. [Open the script](examples/15-6-3.py).

```python
parameters = 2
log_likelihood=-10
print(2*parameters-2*log_likelihood)
```

Expected output

```text
24
```

<a id="quiz-15-6-3"></a>

## Practical quiz

> [!TIP]
> Change `parameters` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-6-3.md) · [Fresh retry](practice/15-6-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.6.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 18 of 22 in this chapter**
> 📍 Course step 293 of 579 · Current lesson 15.6.3
>
> **[Next → 15.6.4 Compare Paired Results and Practical Effects](04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects)**
>
> [← Previous · 15.6.2 Statistical Comparison](02-statistical-comparison.md#statistical-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-6-3)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-3.png)

<!-- learning-navigation: end 15.6.3 bottom -->
