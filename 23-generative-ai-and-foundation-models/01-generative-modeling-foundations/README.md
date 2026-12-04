<!-- node-id: 23.1; role: topic -->
# Generative Modeling Foundations
<!-- learning-navigation: start 23.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 2 of 19 in this chapter**
> 📍 Course step 385 of 579 · Current lesson 23.1
>
> **[Next → 23.2 Large Language Models (LLMs)](../02-large-language-models-llms/README.md#large-language-models-llms)**
>
> [← Previous · 23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-1)

<!-- learning-navigation: end 23.1 top -->

**How likely is an entire generated sequence?** An autoregressive model assigns successive conditional probabilities. If the first token has probability one half and the second has probability one quarter given the first, the sequence probability is one eighth. Different histories can change the next-token distribution.

![steps = [0.5, 0.25] gives 0.125.](../../assets/figures/23-generative-ai-and-foundation-models/01-generative-modeling-foundations/figures/23-1.png)

Follow the input into the calculation. Multiply conditional probabilities in order. A generative model can sample outputs; a classifier can instead return a label for a supplied input.

From the course folder run `python 23-generative-ai-and-foundation-models/01-generative-modeling-foundations/examples/23-1.py`. [Open the script](examples/23-1.py).

```python
steps = [0.5, 0.25]
from math import prod
print(prod(steps))
```

Expected output

```text
0.125
```

<a id="quiz-23-1"></a>

## Practical quiz

> [!TIP]
> Change `steps` to `[0.5, 0.5]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-1.md) · [Fresh retry](practice/23-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 23.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 2 of 19 in this chapter**
> 📍 Course step 385 of 579 · Current lesson 23.1
>
> **[Next → 23.2 Large Language Models (LLMs)](../02-large-language-models-llms/README.md#large-language-models-llms)**
>
> [← Previous · 23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-1)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/01-generative-modeling-foundations/figures/23-1.png)

<!-- learning-navigation: end 23.1 bottom -->
