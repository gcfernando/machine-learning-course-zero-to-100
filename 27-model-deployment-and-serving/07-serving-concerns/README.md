<!-- node-id: 27.7; role: topic -->
# Serving Concerns
<!-- learning-navigation: start 27.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 9 of 10 in this chapter**
> 📍 Course step 442 of 579 · Current lesson 27.7
>
> **[Next → 27.7.1 Test Serving Failure Modes and Edge Deployment](01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment)**
>
> [← Previous · 27.6 Safe Rollout Strategies](../06-safe-rollout-strategies/README.md#safe-rollout-strategies)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-7)

<!-- learning-navigation: end 27.7 top -->

**How much deadline remains for inference?** A 100 ms request budget includes parsing, network time and scoring. When 60 ms have already elapsed, scoring has at most 40 ms remaining. Retry only when the operation is safe to repeat and the residual deadline can accommodate it.

![elapsed = 60 gives 40.](../../assets/figures/27-model-deployment-and-serving/07-serving-concerns/figures/27-7.png)

Follow the input into the calculation. When the budget reaches zero, use the declared timeout or fallback and record the reason.

From the course folder run `python 27-model-deployment-and-serving/07-serving-concerns/examples/27-7.py`. [Open the script](examples/27-7.py).

```python
elapsed = 60
print(max(0,100-elapsed))
```

Expected output

```text
40
```

**Timeouts.** A 100 ms request budget with 85 ms already spent leaves 15 ms. A retry estimated to take 30 ms cannot fit. Record the deadline failure and use the declared fallback where appropriate.

<a id="quiz-27-7"></a>

## Practical quiz

> [!TIP]
> Change `elapsed` to `100`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-7.md) · [Fresh retry](practice/27-7.md). Move on when you can justify your output on a new case.

- [27.7.1 Test Serving Failure Modes and Edge Deployment](01-test-serving-failure-modes-and-edge-deployment.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 27.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 9 of 10 in this chapter**
> 📍 Course step 442 of 579 · Current lesson 27.7
>
> **[Next → 27.7.1 Test Serving Failure Modes and Edge Deployment](01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment)**
>
> [← Previous · 27.6 Safe Rollout Strategies](../06-safe-rollout-strategies/README.md#safe-rollout-strategies)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-7)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/07-serving-concerns/figures/27-7.png)

<!-- learning-navigation: end 27.7 bottom -->
