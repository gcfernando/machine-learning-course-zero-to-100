<!-- node-id: 23.3.1; role: section -->
# Prompt Engineering
<!-- learning-navigation: start 23.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 8 of 19 in this chapter**
> 📍 Course step 391 of 579 · Current lesson 23.3.1
>
> **[Next → 23.3.2 Fine-Tuning](02-fine-tuning.md#fine-tuning)**
>
> [← Previous · 23.3 Adapting Foundation Models](README.md#adapting-foundation-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-1)

<!-- learning-navigation: end 23.3.1 top -->

**Will the examples fit in the prompt?** The task instructions occupy eight tokens in a deliberately tiny 32-token input limit. Each in-context example needs six more. Count the remaining input positions before adding a question; in a shared input/output budget also reserve room for generation.

![examples = 3 gives 6.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-1.png)

Follow the input into the calculation. Test prompts on withheld tasks. A longer prompt does not establish a more reliable answer.

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-1.py`. [Open the script](examples/23-3-1.py).

```python
examples = 3
print(32-8-examples*6)
```

Expected output

```text
6
```

<a id="quiz-23-3-1"></a>

## Practical quiz

> [!TIP]
> Change `examples` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-1.md) · [Fresh retry](practice/23-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 23.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 8 of 19 in this chapter**
> 📍 Course step 391 of 579 · Current lesson 23.3.1
>
> **[Next → 23.3.2 Fine-Tuning](02-fine-tuning.md#fine-tuning)**
>
> [← Previous · 23.3 Adapting Foundation Models](README.md#adapting-foundation-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-1)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-1.png)

<!-- learning-navigation: end 23.3.1 bottom -->
