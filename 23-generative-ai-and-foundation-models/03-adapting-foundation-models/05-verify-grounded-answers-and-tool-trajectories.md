<!-- node-id: 23.3.5; role: section -->
# Verify Grounded Answers and Tool Trajectories
<!-- learning-navigation: start 23.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 12 of 19 in this chapter**
> 📍 Course step 395 of 579 · Current lesson 23.3.5
>
> **[Next → 23.3.6 Connect a Lesson Tool Through Model Context Protocol](06-connect-a-lesson-tool-through-model-context-protocol.md#connect-a-lesson-tool-through-model-context-protocol)**
>
> [← Previous · 23.3.4 Agents and Tool Use](04-agents-and-tool-use.md#agents-and-tool-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-5)

<!-- learning-navigation: end 23.3.5 top -->

**Did the answer cite the evidence it actually used?** A store policy card has stable ID A and states that returns take seven days. The test checks a small structured answer for the right source and number. A matching citation alone cannot validate a wrong claim. Evaluate intermediate tool decisions as well as final text.

![answer = ['A', 7] gives True.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-5.png)

Follow the input into the calculation. For free text, evaluate claim support separately and route uncertain cases to a human reviewer.

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-5.py`. [Open the script](examples/23-3-5.py).

```python
answer = ['A', 7]
print(answer==['A',7])
```

Expected output

```text
True
```

<a id="quiz-23-3-5"></a>

## Practical quiz

> [!TIP]
> Change `answer` to `['A', 30]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-5.md) · [Fresh retry](practice/23-3-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 23.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 12 of 19 in this chapter**
> 📍 Course step 395 of 579 · Current lesson 23.3.5
>
> **[Next → 23.3.6 Connect a Lesson Tool Through Model Context Protocol](06-connect-a-lesson-tool-through-model-context-protocol.md#connect-a-lesson-tool-through-model-context-protocol)**
>
> [← Previous · 23.3.4 Agents and Tool Use](04-agents-and-tool-use.md#agents-and-tool-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-5)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-5.png)

<!-- learning-navigation: end 23.3.5 bottom -->
