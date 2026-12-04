<!-- node-id: 27.1.1; role: section -->
# Reconcile a Batch Run and a Safe Retry
<!-- learning-navigation: start 27.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 3 of 10 in this chapter**
> 📍 Course step 436 of 579 · Current lesson 27.1.1
>
> **[Next → 27.2 Model Packaging and Serialization](../02-model-packaging-and-serialization/README.md#model-packaging-and-serialization)**
>
> [← Previous · 27.1 Deployment Patterns](README.md#deployment-patterns)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-1-1)

<!-- learning-navigation: end 27.1.1 top -->

**How many unique results should replay produce?** A prediction ledger stores a stable request ID and a fingerprint of its payload. Replaying a record with the same ID and bytes reuses the recorded outcome. A changed payload for the same ID is a conflict. An unscored input remains a tracked reject.

![ids = ['p1', 'p2', 'p1'] gives 2.](../../assets/figures/27-model-deployment-and-serving/01-deployment-patterns/figures/27-1-1.png)

Follow the input into the calculation. This counts distinct IDs only. The companion SQLite lab verifies payload equality, six accepted predictions, two rejects and delayed labels.

From the course folder run `python 27-model-deployment-and-serving/01-deployment-patterns/examples/27-1-1.py`. [Open the script](examples/27-1-1.py).

```python
ids = ['p1', 'p2', 'p1']
print(len(set(ids)))
```

Expected output

```text
2
```

<a id="quiz-27-1-1"></a>

## Practical quiz

> [!TIP]
> Change `ids` to `['p2', 'p2']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-1-1.md) · [Fresh retry](practice/27-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 27.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 3 of 10 in this chapter**
> 📍 Course step 436 of 579 · Current lesson 27.1.1
>
> **[Next → 27.2 Model Packaging and Serialization](../02-model-packaging-and-serialization/README.md#model-packaging-and-serialization)**
>
> [← Previous · 27.1 Deployment Patterns](README.md#deployment-patterns)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-1-1)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/01-deployment-patterns/figures/27-1-1.png)

<!-- learning-navigation: end 27.1.1 bottom -->
