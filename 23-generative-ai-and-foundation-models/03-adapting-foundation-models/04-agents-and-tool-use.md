<!-- node-id: 23.3.4; role: section -->
# Agents and Tool Use
<!-- learning-navigation: start 23.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 11 of 19 in this chapter**
> 📍 Course step 394 of 579 · Current lesson 23.3.4
>
> **[Next → 23.3.5 Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories)**
>
> [← Previous · 23.3.3 Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-4)

<!-- learning-navigation: end 23.3.4 top -->

**When should a proposed tool call run?** A tutor offers two named operations. The current exercise grants permission for lookup only. Check both the requested name and the granted permission before dispatch. Record the decision even when it is denied; free-form model output cannot grant a new permission.

![tool = 'lookup' gives allow.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-4.png)

Follow the input into the calculation. Structured arguments, an explicit allowlist and a finite step budget keep a deterministic mock workflow inspectable.

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-4.py`. [Open the script](examples/23-3-4.py).

```python
tool = 'lookup'
approved={'lookup'}
print('allow' if tool in approved else 'deny')
```

Expected output

```text
allow
```

<a id="quiz-23-3-4"></a>

## Practical quiz

> [!TIP]
> Change `tool` to `'change-grade'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-4.md) · [Fresh retry](practice/23-3-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 23.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 11 of 19 in this chapter**
> 📍 Course step 394 of 579 · Current lesson 23.3.4
>
> **[Next → 23.3.5 Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories)**
>
> [← Previous · 23.3.3 Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-4)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-4.png)

<!-- learning-navigation: end 23.3.4 bottom -->
