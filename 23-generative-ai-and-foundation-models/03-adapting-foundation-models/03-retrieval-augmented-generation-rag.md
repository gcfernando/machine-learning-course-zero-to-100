<!-- node-id: 23.3.3; role: section -->
# Retrieval-Augmented Generation (RAG)
<!-- learning-navigation: start 23.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 10 of 19 in this chapter**
> 📍 Course step 393 of 579 · Current lesson 23.3.3
>
> **[Next → 23.3.4 Agents and Tool Use](04-agents-and-tool-use.md#agents-and-tool-use)**
>
> [← Previous · 23.3.2 Fine-Tuning](02-fine-tuning.md#fine-tuning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-3)

<!-- learning-navigation: end 23.3.3 top -->

**Can the retriever surface the supporting paragraph?** A tiny corpus contains two records: A covers parcel weight, B covers train departure. Score each by overlapping query terms, returning only records with at least one match. A real retrieval pipeline needs chunk boundaries, provenance, ranking, and checks for unsupported generations.

![query = 'parcel' gives ['A'].](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-3.png)

Follow the input into the calculation. If no record matches, request more evidence or abstain. A retrieved record is evidence to inspect, not automatic proof of a generated claim.

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-3.py`. [Open the script](examples/23-3-3.py).

```python
query = 'parcel'
docs={'A':'parcel weight','B':'train departure'}
print([k for k,s in docs.items() if query in s.split()])
```

Expected output

```text
['A']
```

<a id="quiz-23-3-3"></a>

## Practical quiz

> [!TIP]
> Change `query` to `'train'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-3.md) · [Fresh retry](practice/23-3-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 23.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 10 of 19 in this chapter**
> 📍 Course step 393 of 579 · Current lesson 23.3.3
>
> **[Next → 23.3.4 Agents and Tool Use](04-agents-and-tool-use.md#agents-and-tool-use)**
>
> [← Previous · 23.3.2 Fine-Tuning](02-fine-tuning.md#fine-tuning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-3)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-3.png)

<!-- learning-navigation: end 23.3.3 bottom -->
