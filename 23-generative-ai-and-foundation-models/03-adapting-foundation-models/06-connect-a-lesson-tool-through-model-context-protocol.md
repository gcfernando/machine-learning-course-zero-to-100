<!-- node-id: 23.3.6; role: section -->
# Connect a Lesson Tool Through Model Context Protocol
<!-- learning-navigation: start 23.3.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 13 of 19 in this chapter**
> 📍 Course step 396 of 579 · Current lesson 23.3.6
>
> **[Next → 23.4 Multimodal Foundation Models](../04-multimodal-foundation-models/README.md#multimodal-foundation-models)**
>
> [← Previous · 23.3.5 Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-6)

<!-- learning-navigation: end 23.3.6 top -->

**How does a local protocol client decide what to call?** An MCP host connects a client to a server that advertises tools and their input schemas. Discovery does not grant authorization. For this read-only teaching mock, allow one known name and require an integer lesson ID between zero and forty. The network-free companion demonstrates listing, argument validation and structured results.

![lesson_id = 7 gives True.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-6.png)

Follow the input into the calculation. Check the declared type before the range. Access approval is a separate host decision.

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-6.py`. [Open the script](examples/23-3-6.py).

```python
lesson_id = 7
print(type(lesson_id) is int and 0<=lesson_id<=40)
```

Expected output

```text
True
```

<a id="quiz-23-3-6"></a>

## Practical quiz

> [!TIP]
> Change `lesson_id` to `41`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-6.md) · [Fresh retry](practice/23-3-6.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 23.3.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 13 of 19 in this chapter**
> 📍 Course step 396 of 579 · Current lesson 23.3.6
>
> **[Next → 23.4 Multimodal Foundation Models](../04-multimodal-foundation-models/README.md#multimodal-foundation-models)**
>
> [← Previous · 23.3.5 Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-6)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-6.png)

<!-- learning-navigation: end 23.3.6 bottom -->
