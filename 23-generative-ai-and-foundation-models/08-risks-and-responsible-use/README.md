<!-- node-id: 23.8; role: topic -->
# Risks and Responsible Use
<!-- learning-navigation: start 23.8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 19 of 19 in this chapter**
> 📍 Course step 402 of 579 · Current lesson 23.8
>
> **[Next → 24 Reinforcement Learning](../../24-reinforcement-learning/README.md#reinforcement-learning)**
>
> [← Previous · 23.7 LLM Engineering and Operations (LLMOps)](../07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-8)

<!-- learning-navigation: end 23.8 top -->

**When should the assistant abstain?** The project requires a cited, verified return-policy record before answering. A scoring rubric separately checks presence of evidence and whether its content supports the answer. When either check fails, the permitted outcome is to abstain and request a policy review.

![checks = [True, True] gives answer.](../../assets/figures/23-generative-ai-and-foundation-models/08-risks-and-responsible-use/figures/23-8.png)

Follow the input into the calculation. Data-source permissions, private information, model limitations and retention requirements remain operational responsibilities.

From the course folder run `python 23-generative-ai-and-foundation-models/08-risks-and-responsible-use/examples/23-8.py`. [Open the script](examples/23-8.py).

```python
checks = [True, True]
print('answer' if all(checks) else 'abstain')
```

Expected output

```text
answer
```

<a id="quiz-23-8"></a>

## Practical quiz

> [!TIP]
> Change `checks` to `[True, False]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-8.md) · [Fresh retry](practice/23-8.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 23.8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 19 of 19 in this chapter**
> 📍 Course step 402 of 579 · Current lesson 23.8
>
> **[Next → 24 Reinforcement Learning](../../24-reinforcement-learning/README.md#reinforcement-learning)**
>
> [← Previous · 23.7 LLM Engineering and Operations (LLMOps)](../07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-8)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/08-risks-and-responsible-use/figures/23-8.png)

<!-- learning-navigation: end 23.8 bottom -->
