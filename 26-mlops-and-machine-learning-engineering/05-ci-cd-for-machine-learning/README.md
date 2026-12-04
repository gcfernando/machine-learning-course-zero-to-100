<!-- node-id: 26.5; role: topic -->
# CI/CD for Machine Learning
<!-- learning-navigation: start 26.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 8 of 11 in this chapter**
> 📍 Course step 430 of 579 · Current lesson 26.5
>
> **[Next → 26.5.1 Promote, Recover and Reproduce a Model Release](01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release)**
>
> [← Previous · 26.4.1 Evolve a Data Contract Safely](../04-ml-pipelines-and-orchestration/01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-5)

<!-- learning-navigation: end 26.5 top -->

**What should a continuous-integration job check before promotion?** The example requires schema checks, tolerable prediction differences and a working fallback. A passing accuracy score alone cannot verify these properties. Record the test versions and observed failures. Deploy only the immutable candidate evaluated by the release gate.

![checks = [True, False, True] gives hold.](../../assets/figures/26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/figures/26-5.png)

Follow the input into the calculation. Use an environment representative of the intended serving path and label the limits of local tests.

From the course folder run `python 26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/examples/26-5.py`. [Open the script](examples/26-5.py).

```python
checks = [True, False, True]
print('eligible' if all(checks) else 'hold')
```

Expected output

```text
hold
```

<a id="quiz-26-5"></a>

## Practical quiz

> [!TIP]
> Change `checks` to `[True, True, True]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-5.md) · [Fresh retry](practice/26-5.md). Move on when you can justify your output on a new case.

- [26.5.1 Promote, Recover and Reproduce a Model Release](01-promote-recover-and-reproduce-a-model-release.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 26.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 8 of 11 in this chapter**
> 📍 Course step 430 of 579 · Current lesson 26.5
>
> **[Next → 26.5.1 Promote, Recover and Reproduce a Model Release](01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release)**
>
> [← Previous · 26.4.1 Evolve a Data Contract Safely](../04-ml-pipelines-and-orchestration/01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-5)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/figures/26-5.png)

<!-- learning-navigation: end 26.5 bottom -->
