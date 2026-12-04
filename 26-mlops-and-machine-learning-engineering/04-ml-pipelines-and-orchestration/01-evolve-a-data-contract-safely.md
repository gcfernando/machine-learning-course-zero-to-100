<!-- node-id: 26.4.1; role: section -->
# Evolve a Data Contract Safely
<!-- learning-navigation: start 26.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 7 of 11 in this chapter**
> 📍 Course step 429 of 579 · Current lesson 26.4.1
>
> **[Next → 26.5 CI/CD for Machine Learning](../05-ci-cd-for-machine-learning/README.md#cicd-for-machine-learning)**
>
> [← Previous · 26.4 ML Pipelines and Orchestration](README.md#ml-pipelines-and-orchestration)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-4-1)

<!-- learning-navigation: end 26.4.1 top -->

**Does the new unit preserve the old prediction?** A request with 100 centimetres represents the same physical length as one metre. Convert both schema versions to a canonical value before scoring. Reject unsupported versions explicitly. The operations lab compares predictions and verifies rejection and recovery.

![request = ['centimetres-v2', 100] gives 1.0.](../../assets/figures/26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/figures/26-4-1.png)

Follow the input into the calculation. If the numeric values were compared without conversion, the version upgrade would change decisions for the same object.

From the course folder run `python 26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/examples/26-4-1.py`. [Open the script](examples/26-4-1.py).

```python
request = ['centimetres-v2', 100]
unit,value=request
scale={'metres-v1':1,'centimetres-v2':100}
print(value/scale[unit] if unit in scale else 'reject')
```

Expected output

```text
1.0
```

<a id="quiz-26-4-1"></a>

## Practical quiz

> [!TIP]
> Change `request` to `['metres-v1', 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-4-1.md) · [Fresh retry](practice/26-4-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 26.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 7 of 11 in this chapter**
> 📍 Course step 429 of 579 · Current lesson 26.4.1
>
> **[Next → 26.5 CI/CD for Machine Learning](../05-ci-cd-for-machine-learning/README.md#cicd-for-machine-learning)**
>
> [← Previous · 26.4 ML Pipelines and Orchestration](README.md#ml-pipelines-and-orchestration)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-4-1)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/figures/26-4-1.png)

<!-- learning-navigation: end 26.4.1 bottom -->
