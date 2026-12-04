<!-- node-id: 26.4; role: topic -->
# ML Pipelines and Orchestration
<!-- learning-navigation: start 26.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 6 of 11 in this chapter**
> 📍 Course step 428 of 579 · Current lesson 26.4
>
> **[Next → 26.4.1 Evolve a Data Contract Safely](01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely)**
>
> [← Previous · 26.3 Versioning and Reproducibility](../03-versioning-and-reproducibility/README.md#versioning-and-reproducibility)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-4)

<!-- learning-navigation: end 26.4 top -->

**Which pipeline steps become stale after the training data change?** A feature build depends on the raw snapshot, and fitting depends on that feature build. The deployed result also depends on fit. Changing the training snapshot invalidates every downstream cache derived from it. Key each task on its inputs and code version.

![changed = 'raw' gives ['raw', 'features', 'fit', 'evaluate'].](../../assets/figures/26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/figures/26-4.png)

Follow the input into the calculation. This example is a linear pipeline. In a dependency graph, invalidate only descendants of changed inputs.

From the course folder run `python 26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/examples/26-4.py`. [Open the script](examples/26-4.py).

```python
changed = 'raw'
order=['raw','features','fit','evaluate']
print(order[order.index(changed):])
```

Expected output

```text
['raw', 'features', 'fit', 'evaluate']
```

<a id="quiz-26-4"></a>

## Practical quiz

> [!TIP]
> Change `changed` to `'features'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-4.md) · [Fresh retry](practice/26-4.md). Move on when you can justify your output on a new case.

- [26.4.1 Evolve a Data Contract Safely](01-evolve-a-data-contract-safely.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 26.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 6 of 11 in this chapter**
> 📍 Course step 428 of 579 · Current lesson 26.4
>
> **[Next → 26.4.1 Evolve a Data Contract Safely](01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely)**
>
> [← Previous · 26.3 Versioning and Reproducibility](../03-versioning-and-reproducibility/README.md#versioning-and-reproducibility)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-4)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/figures/26-4.png)

<!-- learning-navigation: end 26.4 bottom -->
