<!-- node-id: 23.2.2; role: section -->
# Post-Training and Alignment
<!-- learning-navigation: start 23.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 5 of 19 in this chapter**
> 📍 Course step 388 of 579 · Current lesson 23.2.2
>
> **[Next → 23.2.3 Inference and Decoding](03-inference-and-decoding.md#inference-and-decoding)**
>
> [← Previous · 23.2.1 Architecture and Pre-Training](01-architecture-and-pre-training.md#architecture-and-pre-training)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-2-2)

<!-- learning-navigation: end 23.2.2 top -->

**How can a preference comparison guide an update?** Two candidate responses receive human preference labels under a rubric. A preference objective can increase the relative log probability of the preferred response compared with a reference policy. Suppose its log ratio gains 0.6 and the other gains 0.1. Their difference gives the direction of preference reinforcement.

![changes = [0.6, 0.1] gives 0.5.](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-2.png)

Follow the input into the calculation. The difference is a diagnostic margin. Supervised instruction tuning instead scores a supplied target response token by token.

From the course folder run `python 23-generative-ai-and-foundation-models/02-large-language-models-llms/examples/23-2-2.py`. [Open the script](examples/23-2-2.py).

```python
changes = [0.6, 0.1]
preferred,other=changes
print(round(preferred-other,2))
```

Expected output

```text
0.5
```

<a id="quiz-23-2-2"></a>

## Practical quiz

> [!TIP]
> Change `changes` to `[0.2, 0.6]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-2-2.md) · [Fresh retry](practice/23-2-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 23.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 5 of 19 in this chapter**
> 📍 Course step 388 of 579 · Current lesson 23.2.2
>
> **[Next → 23.2.3 Inference and Decoding](03-inference-and-decoding.md#inference-and-decoding)**
>
> [← Previous · 23.2.1 Architecture and Pre-Training](01-architecture-and-pre-training.md#architecture-and-pre-training)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-2-2)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-2.png)

<!-- learning-navigation: end 23.2.2 bottom -->
