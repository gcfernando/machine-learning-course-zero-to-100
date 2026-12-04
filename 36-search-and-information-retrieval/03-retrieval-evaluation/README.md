<!-- node-id: 36.3; role: topic -->
# Retrieval Evaluation
<!-- learning-navigation: start 36.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 6 of 7 in this chapter**
> 📍 Course step 542 of 579 · Current lesson 36.3
>
> **[Next → 36.3.1 Separate Relevance, Index Recall and Downstream Quality](01-separate-relevance-index-recall-and-downstream-quality.md#separate-relevance-index-recall-and-downstream-quality)**
>
> [← Previous · 36.2.1 Compare Candidate Generation and Re-Ranking](../02-dense-and-hybrid-retrieval/01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-36-3)

<!-- learning-navigation: end 36.3 top -->

**How quickly does a reader reach a relevant result?** For a binary relevance list in rank order, reciprocal rank is one divided by the position of the first relevant item. If no item is relevant, use zero. Mean reciprocal rank averages across queries and can hide failures on particular intents.

![relevance = [0, 1, 1] gives 0.5.](../../assets/figures/36-search-and-information-retrieval/03-retrieval-evaluation/figures/36-3.png)

Follow the input into the calculation. A second relevant document does not change reciprocal rank. Use additional metrics when the user needs a collection of answers.

From the course folder run `python 36-search-and-information-retrieval/03-retrieval-evaluation/examples/36-3.py`. [Open the script](examples/36-3.py).

```python
relevance = [0, 1, 1]
hits=[i for i,flag in enumerate(relevance,start=1) if flag]
print(1/hits[0] if hits else 0)
```

Expected output

```text
0.5
```

<a id="quiz-36-3"></a>

## Practical quiz

> [!TIP]
> Change `relevance` to `[1, 0, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/36-3.md) · [Fresh retry](practice/36-3.md). Move on when you can justify your output on a new case.

- [36.3.1 Separate Relevance, Index Recall and Downstream Quality](01-separate-relevance-index-recall-and-downstream-quality.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 36.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 6 of 7 in this chapter**
> 📍 Course step 542 of 579 · Current lesson 36.3
>
> **[Next → 36.3.1 Separate Relevance, Index Recall and Downstream Quality](01-separate-relevance-index-recall-and-downstream-quality.md#separate-relevance-index-recall-and-downstream-quality)**
>
> [← Previous · 36.2.1 Compare Candidate Generation and Re-Ranking](../02-dense-and-hybrid-retrieval/01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-36-3)
> 🔎 [Open full-size figure](../../assets/figures/36-search-and-information-retrieval/03-retrieval-evaluation/figures/36-3.png)

<!-- learning-navigation: end 36.3 bottom -->
