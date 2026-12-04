<!-- node-id: 22.4; role: topic -->
# Measure what candidate generation leaves out
<!-- learning-navigation: start 22.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 5 of 9 in this chapter**
> 📍 Course step 379 of 579 · Current lesson 22.4
>
> **[Next → 22.5 State whether the objective scores items or orders](../05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders)**
>
> [← Previous · 22.3 Inspect a two-tower retrieval score](../03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-4)

<!-- learning-navigation: end 22.4 top -->

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Candidate generation limits the items available to the ranker. A reranker cannot recover an omitted item. Exact embedding retrieval provides a small correctness reference for ANN. HNSW uses a navigable graph, IVF partitions candidate regions and product quantization compresses representations. FAISS, ScaNN and Annoy supply retrieval implementations. Vector databases such as Milvus, Qdrant, Weaviate or pgvector add storage and serving interfaces. Evaluate their recall, filters, freshness, memory and latency under a fixed candidate universe.

![Measure what candidate generation leaves out. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/04-candidate-retrieval-and-vector-search/figures/22.4.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

From the course folder run `python 22-recommender-systems/04-candidate-retrieval-and-vector-search/examples/22.4.py`. The [complete program](examples/22.4.py) also writes the displayed figure.

```python
exact=['A','E']
approximate=['A','B']
recall=len(set(exact)&set(approximate))/len(exact)
values=[recall]
labels=['ANN recall of exact top two']
print('omitted exact item',sorted(set(exact)-set(approximate)))
print([round(float(v),6) for v in values])
```

Expected output

```text
omitted exact item ['E']
[0.5]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<a id="quiz-22-4"></a>

## Practical quiz

> [!TIP]
> The exact top three are [A,B,E] and an approximate result is [A,C,E]. Compute retrieval recall and identify the omitted item. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.4.md) · [Fresh retry](practice/22.4.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 22.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 5 of 9 in this chapter**
> 📍 Course step 379 of 579 · Current lesson 22.4
>
> **[Next → 22.5 State whether the objective scores items or orders](../05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders)**
>
> [← Previous · 22.3 Inspect a two-tower retrieval score](../03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-4)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/04-candidate-retrieval-and-vector-search/figures/22.4.png)

<!-- learning-navigation: end 22.4 bottom -->
