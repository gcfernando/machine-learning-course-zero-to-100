<!-- node-id: 11.4; role: topic -->
# Stacking and Blending
<!-- learning-navigation: start 11.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 10 of 12 in this chapter**
> 📍 Course step 216 of 579 · Current lesson 11.4
>
> **[Next → 11.4.1 Build and Verify an Out-of-Fold Stack](01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack)**
>
> [← Previous · 11.3.3 Modern Gradient Boosting Libraries](../03-boosting/03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-4)

<!-- learning-navigation: end 11.4 top -->

**Which predictions can train a combiner?** A stacker learns how to combine several predictions. Each row used to train the stacker needs predictions from base learners that did not fit that row. In blending a reserved development subset supplies such predictions. Suppose a development fit froze weights 0.25 and 0.75. Apply them unchanged to two forecasts.

![forecasts = [4, 8] gives 7.0.](../../assets/figures/11-ensemble-learning/04-stacking-and-blending/figures/11-4.png)

Follow the input into the calculation. A learned weight is another model parameter. Tuning it on final outcomes consumes the holdout.

From the course folder run `python 11-ensemble-learning/04-stacking-and-blending/examples/11-4.py`. [Open the script](examples/11-4.py).

```python
forecasts = [4, 8]
print(.25*forecasts[0] + .75*forecasts[1])
```

Expected output

```text
7.0
```

<a id="quiz-11-4"></a>

## Practical quiz

> [!TIP]
> Change `forecasts` to `[8, 4]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-4.md) · [Fresh retry](practice/11-4.md). Move on when you can justify your output on a new case.

- [11.4.1 Build and Verify an Out-of-Fold Stack](01-build-and-verify-an-out-of-fold-stack.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 11.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 10 of 12 in this chapter**
> 📍 Course step 216 of 579 · Current lesson 11.4
>
> **[Next → 11.4.1 Build and Verify an Out-of-Fold Stack](01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack)**
>
> [← Previous · 11.3.3 Modern Gradient Boosting Libraries](../03-boosting/03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-4)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/04-stacking-and-blending/figures/11-4.png)

<!-- learning-navigation: end 11.4 bottom -->
