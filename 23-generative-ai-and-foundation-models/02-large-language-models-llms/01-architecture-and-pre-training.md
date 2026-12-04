<!-- node-id: 23.2.1; role: section -->
# Architecture and Pre-Training
<!-- learning-navigation: start 23.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 4 of 19 in this chapter**
> 📍 Course step 387 of 579 · Current lesson 23.2.1
>
> **[Next → 23.2.2 Post-Training and Alignment](02-post-training-and-alignment.md#post-training-and-alignment)**
>
> [← Previous · 23.2 Large Language Models (LLMs)](README.md#large-language-models-llms)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-2-1)

<!-- learning-navigation: end 23.2.1 top -->

**Which earlier positions may influence the next token?** In a causal decoder, position i has access to positions through i. When predicting the following token at index two, indices zero, one and two can contribute. Attention weights depend on query-key similarity, while values carry the mixed information. Position encodings distinguish order.

![position = 2 gives [0, 1, 2].](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-1.png)

Follow the input into the calculation. A future answer token exposed during pretraining would let the network copy the target.

From the course folder run `python 23-generative-ai-and-foundation-models/02-large-language-models-llms/examples/23-2-1.py`. [Open the script](examples/23-2-1.py).

```python
position = 2
print(list(range(position+1)))
```

Expected output

```text
[0, 1, 2]
```

**Positional representations.** A model needs information that distinguishes “dog follows cat” from “cat follows dog.” Absolute position embeddings or relative position schemes supply ordering information to the attention calculation.

**Transformer blocks.** A typical block combines an attention operation and a feed-forward operation with residual connections and normalization. A token mixes information from allowed positions, then transforms its representation within that position.

<a id="quiz-23-2-1"></a>

## Practical quiz

> [!TIP]
> Change `position` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-2-1.md) · [Fresh retry](practice/23-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 23.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 4 of 19 in this chapter**
> 📍 Course step 387 of 579 · Current lesson 23.2.1
>
> **[Next → 23.2.2 Post-Training and Alignment](02-post-training-and-alignment.md#post-training-and-alignment)**
>
> [← Previous · 23.2 Large Language Models (LLMs)](README.md#large-language-models-llms)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-2-1)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2-1.png)

<!-- learning-navigation: end 23.2.1 bottom -->
