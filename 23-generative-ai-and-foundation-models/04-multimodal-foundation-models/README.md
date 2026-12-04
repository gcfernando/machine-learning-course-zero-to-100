<!-- node-id: 23.4; role: topic -->
# Multimodal Foundation Models
<!-- learning-navigation: start 23.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 14 of 19 in this chapter**
> 📍 Course step 397 of 579 · Current lesson 23.4
>
> **[Next → 23.5 Evaluating Generative Models](../05-evaluating-generative-models/README.md#evaluating-generative-models)**
>
> [← Previous · 23.3.6 Connect a Lesson Tool Through Model Context Protocol](../03-adapting-foundation-models/06-connect-a-lesson-tool-through-model-context-protocol.md#connect-a-lesson-tool-through-model-context-protocol)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-4)

<!-- learning-navigation: end 23.4 top -->

**Do the two modalities refer to the same observation?** An image and caption each have an item ID. A contrastive training pair should describe the same item. Swapping captions across records creates an incorrect positive pair even if every image decodes. Audit both identity and meaning on raw samples.

![ids = ['p1', 'p1'] gives True.](../../assets/figures/23-generative-ai-and-foundation-models/04-multimodal-foundation-models/figures/23-4.png)

Follow the input into the calculation. A matching ID checks linkage. Review content and permissions before interpreting cross-modal retrieval scores.

From the course folder run `python 23-generative-ai-and-foundation-models/04-multimodal-foundation-models/examples/23-4.py`. [Open the script](examples/23-4.py).

```python
ids = ['p1', 'p1']
print(ids[0]==ids[1])
```

Expected output

```text
True
```

<a id="quiz-23-4"></a>

## Practical quiz

> [!TIP]
> Change `ids` to `['p1', 'p2']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-4.md) · [Fresh retry](practice/23-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 23.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 14 of 19 in this chapter**
> 📍 Course step 397 of 579 · Current lesson 23.4
>
> **[Next → 23.5 Evaluating Generative Models](../05-evaluating-generative-models/README.md#evaluating-generative-models)**
>
> [← Previous · 23.3.6 Connect a Lesson Tool Through Model Context Protocol](../03-adapting-foundation-models/06-connect-a-lesson-tool-through-model-context-protocol.md#connect-a-lesson-tool-through-model-context-protocol)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-4)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/04-multimodal-foundation-models/figures/23-4.png)

<!-- learning-navigation: end 23.4 bottom -->
