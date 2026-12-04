<!-- node-id: 36.2; role: topic -->
# Dense and Hybrid Retrieval
<!-- learning-navigation: start 36.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 4 of 7 in this chapter**
> 📍 Course step 540 of 579 · Current lesson 36.2
>
> **[Next → 36.2.1 Compare Candidate Generation and Re-Ranking](01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking)**
>
> [← Previous · 36.1.1 Build an Inverted Index and a BM25 Baseline](../01-lexical-retrieval/01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-36-2)

<!-- learning-navigation: end 36.2 top -->

**How do we compare a query with a dense document vector?** Use a two-coordinate teaching representation for maintenance and billing. The query vector [1,0] asks about maintenance. Compute cosine similarity with a document vector. In practice a learned encoder defines the coordinates and must be evaluated against real query intent.

![doc = [3, 4] gives 0.6.](../../assets/figures/36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/figures/36-2.png)

Follow the input into the calculation. Exact search computes this score for every eligible document. Approximate indexes trade speed or memory against recovery of exact neighbors.

From the course folder run `python 36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/examples/36-2.py`. [Open the script](examples/36-2.py).

```python
doc = [3, 4]
import math
print(round(doc[0]/math.hypot(*doc),3))
```

Expected output

```text
0.6
```

<a id="quiz-36-2"></a>

## Practical quiz

> [!TIP]
> Change `doc` to `[4, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/36-2.md) · [Fresh retry](practice/36-2.md). Move on when you can justify your output on a new case.

- [36.2.1 Compare Candidate Generation and Re-Ranking](01-compare-candidate-generation-and-re-ranking.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 36.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 4 of 7 in this chapter**
> 📍 Course step 540 of 579 · Current lesson 36.2
>
> **[Next → 36.2.1 Compare Candidate Generation and Re-Ranking](01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking)**
>
> [← Previous · 36.1.1 Build an Inverted Index and a BM25 Baseline](../01-lexical-retrieval/01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-36-2)
> 🔎 [Open full-size figure](../../assets/figures/36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/figures/36-2.png)

<!-- learning-navigation: end 36.2 bottom -->
