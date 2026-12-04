<!-- node-id: 23.3; role: topic -->
# Adapting Foundation Models
<!-- learning-navigation: start 23.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 7 of 19 in this chapter**
> 📍 Course step 390 of 579 · Current lesson 23.3
>
> **[Next → 23.3.1 Prompt Engineering](01-prompt-engineering.md#prompt-engineering)**
>
> [← Previous · 23.2.3 Inference and Decoding](../02-large-language-models-llms/03-inference-and-decoding.md#inference-and-decoding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3)

<!-- learning-navigation: end 23.3 top -->

**Which weights must a small adapter learn?** A square layer has width four and sixteen base parameters. A rank-r low-rank update uses two learned factors of shapes four by r and r by four. Freeze the base and count the trainable numbers. Prompting changes inputs instead; full fine-tuning updates the base.

![rank = 1 gives 8.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3.png)

Follow the input into the calculation. A larger rank increases capacity but can remove the parameter advantage for tiny layers.

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3.py`. [Open the script](examples/23-3.py).

```python
rank = 1
print(4*rank+rank*4)
```

Expected output

```text
8
```

<a id="quiz-23-3"></a>

## Practical quiz

> [!TIP]
> Change `rank` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3.md) · [Fresh retry](practice/23-3.md). Move on when you can justify your output on a new case.

- [23.3.1 Prompt Engineering](01-prompt-engineering.md)
- [23.3.2 Fine-Tuning](02-fine-tuning.md)
- [23.3.3 Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md)
- [23.3.4 Agents and Tool Use](04-agents-and-tool-use.md)
- [23.3.5 Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md)
- [23.3.6 Connect a Lesson Tool Through Model Context Protocol](06-connect-a-lesson-tool-through-model-context-protocol.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 23.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 7 of 19 in this chapter**
> 📍 Course step 390 of 579 · Current lesson 23.3
>
> **[Next → 23.3.1 Prompt Engineering](01-prompt-engineering.md#prompt-engineering)**
>
> [← Previous · 23.2.3 Inference and Decoding](../02-large-language-models-llms/03-inference-and-decoding.md#inference-and-decoding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3.png)

<!-- learning-navigation: end 23.3 bottom -->
