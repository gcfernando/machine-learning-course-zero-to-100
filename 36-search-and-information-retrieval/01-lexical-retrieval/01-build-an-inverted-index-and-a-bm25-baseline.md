<!-- node-id: 36.1.1; role: section -->
# Build an Inverted Index and a BM25 Baseline
<!-- learning-navigation: start 36.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 3 of 7 in this chapter**
> 📍 Course step 539 of 579 · Current lesson 36.1.1
>
> **[Next → 36.2 Dense and Hybrid Retrieval](../02-dense-and-hybrid-retrieval/README.md#dense-and-hybrid-retrieval)**
>
> [← Previous · 36.1 Lexical Retrieval](README.md#lexical-retrieval)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-36-1-1)

<!-- learning-navigation: end 36.1.1 top -->

**How much does repeating a matched term help?** At average document length the BM25 term-frequency factor is tf(k1+1)/(tf+k1). Doubling the count from one to two gives less than twice the gain because term frequency saturates. In a full index multiply by inverse document frequency and normalize for document length.

![tf = 1 gives 1.0.](../../assets/figures/36-search-and-information-retrieval/01-lexical-retrieval/figures/36-1-1.png)

Follow the input into the calculation. An uncommon term usually distinguishes fewer documents. The runnable corpus lab calculates document frequency from all indexed documents.

From the course folder run `python 36-search-and-information-retrieval/01-lexical-retrieval/examples/36-1-1.py`. [Open the script](examples/36-1-1.py).

```python
tf = 1
k1=1.2
print(round(tf*(k1+1)/(tf+k1),3))
```

Expected output

```text
1.0
```

<a id="quiz-36-1-1"></a>

## Practical quiz

> [!TIP]
> Change `tf` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/36-1-1.md) · [Fresh retry](practice/36-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 36.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 3 of 7 in this chapter**
> 📍 Course step 539 of 579 · Current lesson 36.1.1
>
> **[Next → 36.2 Dense and Hybrid Retrieval](../02-dense-and-hybrid-retrieval/README.md#dense-and-hybrid-retrieval)**
>
> [← Previous · 36.1 Lexical Retrieval](README.md#lexical-retrieval)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-36-1-1)
> 🔎 [Open full-size figure](../../assets/figures/36-search-and-information-retrieval/01-lexical-retrieval/figures/36-1-1.png)

<!-- learning-navigation: end 36.1.1 bottom -->
