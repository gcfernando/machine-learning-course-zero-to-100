<!-- node-id: 27.1; role: topic -->
# Deployment Patterns
<!-- learning-navigation: start 27.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 2 of 10 in this chapter**
> 📍 Course step 435 of 579 · Current lesson 27.1
>
> **[Next → 27.1.1 Reconcile a Batch Run and a Safe Retry](01-reconcile-a-batch-run-and-a-safe-retry.md#reconcile-a-batch-run-and-a-safe-retry)**
>
> [← Previous · 27 Model Deployment and Serving](../README.md#model-deployment-and-serving)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-1)

<!-- learning-navigation: end 27.1 top -->

**Should this prediction wait for a batch?** A report refresh runs every 15 minutes. A request at minute eight waits seven minutes for the next run. Online scoring can reduce that delay but introduces availability and latency requirements. Edge inference can also work with intermittent network access.

![minute = 8 gives 7.](../../assets/figures/27-model-deployment-and-serving/01-deployment-patterns/figures/27-1.png)

Follow the input into the calculation. A job arriving exactly on a boundary is eligible immediately under this scheduler convention.

From the course folder run `python 27-model-deployment-and-serving/01-deployment-patterns/examples/27-1.py`. [Open the script](examples/27-1.py).

```python
minute = 8
print((-minute)%15)
```

Expected output

```text
7
```

<a id="quiz-27-1"></a>

## Practical quiz

> [!TIP]
> Change `minute` to `14`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-1.md) · [Fresh retry](practice/27-1.md). Move on when you can justify your output on a new case.

- [27.1.1 Reconcile a Batch Run and a Safe Retry](01-reconcile-a-batch-run-and-a-safe-retry.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 27.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 2 of 10 in this chapter**
> 📍 Course step 435 of 579 · Current lesson 27.1
>
> **[Next → 27.1.1 Reconcile a Batch Run and a Safe Retry](01-reconcile-a-batch-run-and-a-safe-retry.md#reconcile-a-batch-run-and-a-safe-retry)**
>
> [← Previous · 27 Model Deployment and Serving](../README.md#model-deployment-and-serving)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-1)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/01-deployment-patterns/figures/27-1.png)

<!-- learning-navigation: end 27.1 bottom -->
