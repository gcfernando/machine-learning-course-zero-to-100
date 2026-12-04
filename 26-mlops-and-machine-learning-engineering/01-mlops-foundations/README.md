<!-- node-id: 26.1; role: topic -->
# MLOps Foundations
<!-- learning-navigation: start 26.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 2 of 11 in this chapter**
> 📍 Course step 424 of 579 · Current lesson 26.1
>
> **[Next → 26.2 Software Engineering for ML](../02-software-engineering-for-ml/README.md#software-engineering-for-ml)**
>
> [← Previous · 26 MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-1)

<!-- learning-navigation: end 26.1 top -->

**What would allow a colleague to reproduce yesterday's model?** An operational model depends on data, code and environment, in addition to its learned parameters. A run record should identify all four. Link the evaluation decision and rollback target as well. If a data revision is missing, a colleague cannot reliably recreate the training inputs.

![record = ['code', 'env', 'model'] gives ['data'].](../../assets/figures/26-mlops-and-machine-learning-engineering/01-mlops-foundations/figures/26-1.png)

Follow the input into the calculation. Reproducibility also depends on accessible underlying files and deterministic or tolerance-based checks.

From the course folder run `python 26-mlops-and-machine-learning-engineering/01-mlops-foundations/examples/26-1.py`. [Open the script](examples/26-1.py).

```python
record = ['code', 'env', 'model']
print(sorted({'data','code','env','model'}-set(record)))
```

Expected output

```text
['data']
```

<a id="quiz-26-1"></a>

## Practical quiz

> [!TIP]
> Change `record` to `['code', 'env', 'model', 'data']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-1.md) · [Fresh retry](practice/26-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 26.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 2 of 11 in this chapter**
> 📍 Course step 424 of 579 · Current lesson 26.1
>
> **[Next → 26.2 Software Engineering for ML](../02-software-engineering-for-ml/README.md#software-engineering-for-ml)**
>
> [← Previous · 26 MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-1)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/01-mlops-foundations/figures/26-1.png)

<!-- learning-navigation: end 26.1 bottom -->
