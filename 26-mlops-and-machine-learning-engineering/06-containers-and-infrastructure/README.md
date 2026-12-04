<!-- node-id: 26.6; role: topic -->
# Containers and Infrastructure
<!-- learning-navigation: start 26.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 10 of 11 in this chapter**
> 📍 Course step 432 of 579 · Current lesson 26.6
>
> **[Next → 26.7 Governance and Documentation](../07-governance-and-documentation/README.md#governance-and-documentation)**
>
> [← Previous · 26.5.1 Promote, Recover and Reproduce a Model Release](../05-ci-cd-for-machine-learning/01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-6)

<!-- learning-navigation: end 26.6 top -->

**Will a packaged worker fit its memory budget?** A packaged runtime needs room for library code, model weights and working arrays. Add them before comparing with the deployment limit. Containerization packages dependencies, while the host still supplies resources and the kernel. Use the same entry point for the smoke test and normal scoring.

![budget = 500 gives True.](../../assets/figures/26-mlops-and-machine-learning-engineering/06-containers-and-infrastructure/figures/26-6.png)

Follow the input into the calculation. This arithmetic checks a planning assumption. Measure peak resident memory and actual request load on the target environment.

From the course folder run `python 26-mlops-and-machine-learning-engineering/06-containers-and-infrastructure/examples/26-6.py`. [Open the script](examples/26-6.py).

```python
budget = 500
weights,runtime,buffers=200,180,120
print(weights+runtime+buffers<=budget)
```

Expected output

```text
True
```

<a id="quiz-26-6"></a>

## Practical quiz

> [!TIP]
> Change `budget` to `600`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-6.md) · [Fresh retry](practice/26-6.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 26.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 10 of 11 in this chapter**
> 📍 Course step 432 of 579 · Current lesson 26.6
>
> **[Next → 26.7 Governance and Documentation](../07-governance-and-documentation/README.md#governance-and-documentation)**
>
> [← Previous · 26.5.1 Promote, Recover and Reproduce a Model Release](../05-ci-cd-for-machine-learning/01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-6)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/06-containers-and-infrastructure/figures/26-6.png)

<!-- learning-navigation: end 26.6 bottom -->
