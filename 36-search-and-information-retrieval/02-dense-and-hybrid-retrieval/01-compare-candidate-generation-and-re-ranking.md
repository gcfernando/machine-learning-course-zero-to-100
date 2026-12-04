<!-- node-id: 36.2.1; role: section -->
# Compare Candidate Generation and Re-Ranking
<!-- learning-navigation: start 36.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 5 of 7 in this chapter**
> 📍 Course step 541 of 579 · Current lesson 36.2.1
>
> **[Next → 36.3 Retrieval Evaluation](../03-retrieval-evaluation/README.md#retrieval-evaluation)**
>
> [← Previous · 36.2 Dense and Hybrid Retrieval](README.md#dense-and-hybrid-retrieval)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-36-2-1)

<!-- learning-navigation: end 36.2.1 top -->

**Can reranking recover a document the first stage missed?** The first stage proposes a small candidate list. A second-stage model spends more computation on each candidate. The relevant document R can reach the top only if it survived filtering and candidate generation. Measure recall before blaming reranking.

![candidates = ['A', 'R'] gives eligible.](../../assets/figures/36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/figures/36-2-1.png)

Follow the input into the calculation. A high-scoring irrelevant near-match is a hard negative. Use held-out judgments to distinguish ranking improvements from memorization.

From the course folder run `python 36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/examples/36-2-1.py`. [Open the script](examples/36-2-1.py).

```python
candidates = ['A', 'R']
print('eligible' if 'R' in candidates else 'missed')
```

Expected output

```text
eligible
```

<a id="quiz-36-2-1"></a>

## Practical quiz

> [!TIP]
> Change `candidates` to `['A', 'B']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/36-2-1.md) · [Fresh retry](practice/36-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 36.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 5 of 7 in this chapter**
> 📍 Course step 541 of 579 · Current lesson 36.2.1
>
> **[Next → 36.3 Retrieval Evaluation](../03-retrieval-evaluation/README.md#retrieval-evaluation)**
>
> [← Previous · 36.2 Dense and Hybrid Retrieval](README.md#dense-and-hybrid-retrieval)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-36-2-1)
> 🔎 [Open full-size figure](../../assets/figures/36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/figures/36-2-1.png)

<!-- learning-navigation: end 36.2.1 bottom -->
