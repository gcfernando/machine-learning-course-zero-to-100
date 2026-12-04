<!-- node-id: 23.3.2; role: section -->
# Fine-Tuning
<!-- learning-navigation: start 23.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 9 of 19 in this chapter**
> 📍 Course step 392 of 579 · Current lesson 23.3.2
>
> **[Next → 23.3.3 Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag)**
>
> [← Previous · 23.3.1 Prompt Engineering](01-prompt-engineering.md#prompt-engineering)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-2)

<!-- learning-navigation: end 23.3.2 top -->

**What does one low-rank weight update do?** Use a two-coordinate row vector with a frozen weight and one trainable direction. For a rank-one update, first take the inner product of the input and direction [1,−1], then multiply by the output factor two. Equal input coordinates cancel in this update.

![inputs = [3, 1] gives 4.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-2.png)

Follow the input into the calculation. This is the additive contribution to the frozen prediction. Validate the adapted model on held-out examples.

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-2.py`. [Open the script](examples/23-3-2.py).

```python
inputs = [3, 1]
print(2*(inputs[0]-inputs[1]))
```

Expected output

```text
4
```

<a id="quiz-23-3-2"></a>

## Practical quiz

> [!TIP]
> Change `inputs` to `[1, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-2.md) · [Fresh retry](practice/23-3-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 23.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 9 of 19 in this chapter**
> 📍 Course step 392 of 579 · Current lesson 23.3.2
>
> **[Next → 23.3.3 Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag)**
>
> [← Previous · 23.3.1 Prompt Engineering](01-prompt-engineering.md#prompt-engineering)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-2)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-2.png)

<!-- learning-navigation: end 23.3.2 bottom -->
