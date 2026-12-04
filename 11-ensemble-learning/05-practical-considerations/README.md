<!-- node-id: 11.5; role: topic -->
# Practical Considerations
<!-- learning-navigation: start 11.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 12 of 12 in this chapter**
> 📍 Course step 218 of 579 · Current lesson 11.5
>
> **[Next → 12 Unsupervised learning](../../12-unsupervised-learning/README.md#unsupervised-learning)**
>
> [← Previous · 11.4.1 Build and Verify an Out-of-Fold Stack](../04-stacking-and-blending/01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-5)

<!-- learning-navigation: end 11.5 top -->

**Does the ensemble earn its extra runtime?** A policy permits at most 12 ms for scoring. Four equal serial members at 4 ms each need 16 ms before overhead. Measure end-to-end latency and compare the ensemble with a simpler baseline on the same untouched records.

![members = 4 gives 16 False.](../../assets/figures/11-ensemble-learning/05-practical-considerations/figures/11-5.png)

Follow the input into the calculation. This arithmetic assumes serial execution with no overhead. Use a latency distribution under realistic load for a deployment decision.

From the course folder run `python 11-ensemble-learning/05-practical-considerations/examples/11-5.py`. [Open the script](examples/11-5.py).

```python
members = 4
cost_ms = members*4
print(cost_ms, cost_ms<=12)
```

Expected output

```text
16 False
```

<a id="quiz-11-5"></a>

## Practical quiz

> [!TIP]
> Change `members` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-5.md) · [Fresh retry](practice/11-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 11.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 12 of 12 in this chapter**
> 📍 Course step 218 of 579 · Current lesson 11.5
>
> **[Next → 12 Unsupervised learning](../../12-unsupervised-learning/README.md#unsupervised-learning)**
>
> [← Previous · 11.4.1 Build and Verify an Out-of-Fold Stack](../04-stacking-and-blending/01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-5)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/05-practical-considerations/figures/11-5.png)

<!-- learning-navigation: end 11.5 bottom -->
