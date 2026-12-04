<!-- node-id: 15.6.4; role: section -->
# Compare Paired Results and Practical Effects
<!-- learning-navigation: start 15.6.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 19 of 22 in this chapter**
> 📍 Course step 294 of 579 · Current lesson 15.6.4
>
> **[Next → 15.7 Robustness and Reliability Testing](../07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing)**
>
> [← Previous · 15.6.3 Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md#information-criteria-statistical-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-6-4)

<!-- learning-navigation: end 15.6.4 top -->

**Is a measured improvement large enough to matter?** A system requires an average saving of two minutes per case. Paired savings of 1,3,2 average exactly two. This passes the size criterion but the variation matters. Prespecify a confidence procedure and enough effective units before deployment.

![saved = [1, 3, 2] gives True.](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-4.png)

Follow the input into the calculation. The threshold is a practical decision rule. Its boolean result is not a statistical test.

From the course folder run `python 15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/examples/15-6-4.py`. [Open the script](examples/15-6-4.py).

```python
saved = [1, 3, 2]
from statistics import mean
print(mean(saved)>=2)
```

Expected output

```text
True
```

<a id="quiz-15-6-4"></a>

## Practical quiz

> [!TIP]
> Change `saved` to `[1, 1, 2]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-6-4.md) · [Fresh retry](practice/15-6-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.6.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 19 of 22 in this chapter**
> 📍 Course step 294 of 579 · Current lesson 15.6.4
>
> **[Next → 15.7 Robustness and Reliability Testing](../07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing)**
>
> [← Previous · 15.6.3 Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md#information-criteria-statistical-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-6-4)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-4.png)

<!-- learning-navigation: end 15.6.4 bottom -->
