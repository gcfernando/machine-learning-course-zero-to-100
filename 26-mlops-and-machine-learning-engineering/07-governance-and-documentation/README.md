<!-- node-id: 26.7; role: topic -->
# Governance and Documentation
<!-- learning-navigation: start 26.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 11 of 11 in this chapter**
> 📍 Course step 433 of 579 · Current lesson 26.7
>
> **[Next → 27 Model Deployment and Serving](../../27-model-deployment-and-serving/README.md#model-deployment-and-serving)**
>
> [← Previous · 26.6 Containers and Infrastructure](../06-containers-and-infrastructure/README.md#containers-and-infrastructure)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-7)

<!-- learning-navigation: end 26.7 top -->

**Can a reviewer trace a decision to an approved release?** A governance record associates a request with a model version, data contract and decision timestamp. Retain the minimum fields justified for investigation and define access and retention rules. A model card should describe intended uses, evaluation and known limitations.

![fields = ['version', 'time'] gives ['schema'].](../../assets/figures/26-mlops-and-machine-learning-engineering/07-governance-and-documentation/figures/26-7.png)

Follow the input into the calculation. Avoid storing raw personal data solely to demonstrate traceability. The local exercises use synthetic inputs.

From the course folder run `python 26-mlops-and-machine-learning-engineering/07-governance-and-documentation/examples/26-7.py`. [Open the script](examples/26-7.py).

```python
fields = ['version', 'time']
print(sorted({'version','time','schema'}-set(fields)))
```

Expected output

```text
['schema']
```

<a id="quiz-26-7"></a>

## Practical quiz

> [!TIP]
> Change `fields` to `['version', 'time', 'schema']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-7.md) · [Fresh retry](practice/26-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 26.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 11 of 11 in this chapter**
> 📍 Course step 433 of 579 · Current lesson 26.7
>
> **[Next → 27 Model Deployment and Serving](../../27-model-deployment-and-serving/README.md#model-deployment-and-serving)**
>
> [← Previous · 26.6 Containers and Infrastructure](../06-containers-and-infrastructure/README.md#containers-and-infrastructure)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-7)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/07-governance-and-documentation/figures/26-7.png)

<!-- learning-navigation: end 26.7 bottom -->
