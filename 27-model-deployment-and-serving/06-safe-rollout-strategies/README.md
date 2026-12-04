<!-- node-id: 27.6; role: topic -->
# Safe Rollout Strategies
<!-- learning-navigation: start 27.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 8 of 10 in this chapter**
> 📍 Course step 441 of 579 · Current lesson 27.6
>
> **[Next → 27.7 Serving Concerns](../07-serving-concerns/README.md#serving-concerns)**
>
> [← Previous · 27.5 Model Optimization for Inference](../05-model-optimization-for-inference/README.md#model-optimization-for-inference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-6)

<!-- learning-navigation: end 27.6 top -->

**When should a canary roll back?** Before rollout, define an error-rate threshold of 5% on a 100-request synthetic canary. If errors exceed five, return traffic to the approved version, log the event and compare outcomes on a frozen sample. A shadow deployment instead observes predictions without controlling traffic.

![errors = 6 gives rollback.](../../assets/figures/27-model-deployment-and-serving/06-safe-rollout-strategies/figures/27-6.png)

Follow the input into the calculation. The boundary is strict in this fixture. In a real rollout predeclare statistical and operational evidence as well as a recovery path.

From the course folder run `python 27-model-deployment-and-serving/06-safe-rollout-strategies/examples/27-6.py`. [Open the script](examples/27-6.py).

```python
errors = 6
print('rollback' if errors/100>.05 else 'continue monitoring')
```

Expected output

```text
rollback
```

**Champion–challenger approaches.** Keep the approved model serving while scoring the candidate on the same permitted requests. Compare paired outcomes under declared criteria and verify rollback before promoting the candidate.

<a id="quiz-27-6"></a>

## Practical quiz

> [!TIP]
> Change `errors` to `5`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-6.md) · [Fresh retry](practice/27-6.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 27.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 8 of 10 in this chapter**
> 📍 Course step 441 of 579 · Current lesson 27.6
>
> **[Next → 27.7 Serving Concerns](../07-serving-concerns/README.md#serving-concerns)**
>
> [← Previous · 27.5 Model Optimization for Inference](../05-model-optimization-for-inference/README.md#model-optimization-for-inference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-6)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/06-safe-rollout-strategies/figures/27-6.png)

<!-- learning-navigation: end 27.6 bottom -->
