<!-- node-id: 23.5; role: topic -->
# Evaluating Generative Models
<!-- learning-navigation: start 23.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 15 of 19 in this chapter**
> 📍 Course step 398 of 579 · Current lesson 23.5
>
> **[Next → 23.6 Other Generative Model Families](../06-other-generative-model-families/README.md#other-generative-model-families)**
>
> [← Previous · 23.4 Multimodal Foundation Models](../04-multimodal-foundation-models/README.md#multimodal-foundation-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-5)

<!-- learning-navigation: end 23.5 top -->

**How much of a generated answer is supported?** Split a response into atomic claims. Three records in the worked answer have support judgments true, false and true. Report the supported fraction with its denominator and retain unsupported claims for review. A fluent response can receive a poor grounding score.

![checks = [True, False, True] gives 0.667.](../../assets/figures/23-generative-ai-and-foundation-models/05-evaluating-generative-models/figures/23-5.png)

Follow the input into the calculation. Human judgment criteria and the completeness of the evidence set affect the labels.

From the course folder run `python 23-generative-ai-and-foundation-models/05-evaluating-generative-models/examples/23-5.py`. [Open the script](examples/23-5.py).

```python
checks = [True, False, True]
print(round(sum(checks)/len(checks),3))
```

Expected output

```text
0.667
```

<a id="quiz-23-5"></a>

## Practical quiz

> [!TIP]
> Change `checks` to `[True, True]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-5.md) · [Fresh retry](practice/23-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 23.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 15 of 19 in this chapter**
> 📍 Course step 398 of 579 · Current lesson 23.5
>
> **[Next → 23.6 Other Generative Model Families](../06-other-generative-model-families/README.md#other-generative-model-families)**
>
> [← Previous · 23.4 Multimodal Foundation Models](../04-multimodal-foundation-models/README.md#multimodal-foundation-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-5)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/05-evaluating-generative-models/figures/23-5.png)

<!-- learning-navigation: end 23.5 bottom -->
