<!-- node-id: 23.2; role: topic -->
# Large Language Models (LLMs)
<!-- learning-navigation: start 23.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 3 of 19 in this chapter**
> 📍 Course step 386 of 579 · Current lesson 23.2
>
> **[Next → 23.2.1 Architecture and Pre-Training](01-architecture-and-pre-training.md#architecture-and-pre-training)**
>
> [← Previous · 23.1 Generative Modeling Foundations](../01-generative-modeling-foundations/README.md#generative-modeling-foundations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-2)

<!-- learning-navigation: end 23.2 top -->

**Why count tokens instead of words?** A tiny vocabulary splits packing into pack and ing. The two pieces occupy separate positions. Real language models use a tokenizer with a fixed vocabulary and a mapping from token IDs to vectors. Character lengths and token lengths need not agree.

![pieces = ['pack', 'ing'] gives 2.](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2.png)

Follow the input into the calculation. The supplied pieces already represent tokenizer output. Do not infer the size of a real model's context from a word count.

From the course folder run `python 23-generative-ai-and-foundation-models/02-large-language-models-llms/examples/23-2.py`. [Open the script](examples/23-2.py).

```python
pieces = ['pack', 'ing']
print(len(pieces))
```

Expected output

```text
2
```

**Tokenizers.** A tokenizer turns text into a sequence of IDs. A toy word tokenizer might map “red box” to [4,7]. A subword tokenizer may split an unfamiliar spelling into several IDs, changing the usable context length.

**Vocabularies.** A vocabulary assigns a stable ID to each allowed token. Reordering it after training makes the same integer refer to a different embedding. Store the tokenizer and weights as a compatible pair.

<a id="quiz-23-2"></a>

## Practical quiz

> [!TIP]
> Change `pieces` to `['box']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-2.md) · [Fresh retry](practice/23-2.md). Move on when you can justify your output on a new case.

- [23.2.1 Architecture and Pre-Training](01-architecture-and-pre-training.md)
- [23.2.2 Post-Training and Alignment](02-post-training-and-alignment.md)
- [23.2.3 Inference and Decoding](03-inference-and-decoding.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 23.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 3 of 19 in this chapter**
> 📍 Course step 386 of 579 · Current lesson 23.2
>
> **[Next → 23.2.1 Architecture and Pre-Training](01-architecture-and-pre-training.md#architecture-and-pre-training)**
>
> [← Previous · 23.1 Generative Modeling Foundations](../01-generative-modeling-foundations/README.md#generative-modeling-foundations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-2)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2.png)

<!-- learning-navigation: end 23.2 bottom -->
