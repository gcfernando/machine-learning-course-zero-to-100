<!-- node-id: 36.1; role: topic -->
# Lexical Retrieval
<!-- learning-navigation: start 36.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 2 of 7 in this chapter**
> 📍 Course step 538 of 579 · Current lesson 36.1
>
> **[Next → 36.1.1 Build an Inverted Index and a BM25 Baseline](01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline)**
>
> [← Previous · 36 Search and Information Retrieval](../README.md#search-and-information-retrieval)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-36-1)

<!-- learning-navigation: end 36.1 top -->

**Which documents mention a term?** Split three maintenance notes into lowercase words. An inverted index maps each term to the IDs of documents containing it. Repeated terms can increase term frequency while the posting list still contains the document only once.

![query = 'filter' gives [0, 1].](../../assets/figures/36-search-and-information-retrieval/01-lexical-retrieval/figures/36-1.png)

Follow the input into the calculation. Exact term matching misses synonyms such as strainer. Inspect the tokens before attributing an empty result to ranking.

From the course folder run `python 36-search-and-information-retrieval/01-lexical-retrieval/examples/36-1.py`. [Open the script](examples/36-1.py).

```python
query = 'filter'
docs=['clean filter filter','valve filter','inspect hose']
print([i for i,doc in enumerate(docs) if query in doc.split()])
```

Expected output

```text
[0, 1]
```

<a id="quiz-36-1"></a>

## Practical quiz

> [!TIP]
> Change `query` to `'valve'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/36-1.md) · [Fresh retry](practice/36-1.md). Move on when you can justify your output on a new case.

- [36.1.1 Build an Inverted Index and a BM25 Baseline](01-build-an-inverted-index-and-a-bm25-baseline.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 36.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 2 of 7 in this chapter**
> 📍 Course step 538 of 579 · Current lesson 36.1
>
> **[Next → 36.1.1 Build an Inverted Index and a BM25 Baseline](01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline)**
>
> [← Previous · 36 Search and Information Retrieval](../README.md#search-and-information-retrieval)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-36-1)
> 🔎 [Open full-size figure](../../assets/figures/36-search-and-information-retrieval/01-lexical-retrieval/figures/36-1.png)

<!-- learning-navigation: end 36.1 bottom -->
