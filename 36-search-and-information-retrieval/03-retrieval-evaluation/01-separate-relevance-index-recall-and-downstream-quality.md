<!-- node-id: 36.3.1; role: section -->
# Separate Relevance, Index Recall and Downstream Quality
<!-- learning-navigation: start 36.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 7 of 7 in this chapter**
> 📍 Course step 543 of 579 · Current lesson 36.3.1
>
> **[Next → 37 Audio and speech machine learning](../../37-audio-and-speech-ml/README.md#audio-and-speech-machine-learning)**
>
> [← Previous · 36.3 Retrieval Evaluation](README.md#retrieval-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-36-3-1)

<!-- learning-navigation: end 36.3.1 top -->

**How much of the exact neighbor set did a fast index recover?** With an exact top-two set A,B, compare the approximate top-two IDs. This is index recall relative to the exact vector search. Separately compare the actual ranked documents with human relevance judgments, and check whether an answer is supported by a retrieved passage.

![approx = ['A', 'C'] gives 0.5.](../../assets/figures/36-search-and-information-retrieval/03-retrieval-evaluation/figures/36-3-1.png)

Follow the input into the calculation. Matching exact neighbors verifies the search algorithm's fidelity. It says nothing about whether the encoder represents the user's intent well.

From the course folder run `python 36-search-and-information-retrieval/03-retrieval-evaluation/examples/36-3-1.py`. [Open the script](examples/36-3-1.py).

```python
approx = ['A', 'C']
print(len({'A','B'} & set(approx))/2)
```

Expected output

```text
0.5
```

<a id="quiz-36-3-1"></a>

## Practical quiz

> [!TIP]
> Change `approx` to `['B', 'A']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/36-3-1.md) · [Fresh retry](practice/36-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 36.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 7 of 7 in this chapter**
> 📍 Course step 543 of 579 · Current lesson 36.3.1
>
> **[Next → 37 Audio and speech machine learning](../../37-audio-and-speech-ml/README.md#audio-and-speech-machine-learning)**
>
> [← Previous · 36.3 Retrieval Evaluation](README.md#retrieval-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-36-3-1)
> 🔎 [Open full-size figure](../../assets/figures/36-search-and-information-retrieval/03-retrieval-evaluation/figures/36-3-1.png)

<!-- learning-navigation: end 36.3.1 bottom -->
