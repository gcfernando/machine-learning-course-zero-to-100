<!-- node-id: 22.3; role: topic -->
# Inspect a two-tower retrieval score
<!-- learning-navigation: start 22.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 4 of 9 in this chapter**
> 📍 Course step 378 of 579 · Current lesson 22.3
>
> **[Next → 22.4 Measure what candidate generation leaves out](../04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out)**
>
> [← Previous · 22.2 Compare a popularity score and content similarity](../02-classical-approaches/README.md#compare-a-popularity-score-and-content-similarity)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-3)

<!-- learning-navigation: end 22.3 top -->

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

A dual encoder maps user context and an item into compatible embedding spaces, and a dot product or other declared similarity ranks candidates. Neural collaborative filtering can learn an interaction function. Wide & Deep and DeepFM combine feature interactions differently. GRU4Rec, SASRec and BERT4Rec use sequence or session structure under explicit masking contracts; LightGCN propagates interaction graph representations. All need temporal and identity boundaries that prevent future feedback entering fitting.

![Inspect a two-tower retrieval score. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/03-deep-learning-for-recommendations/figures/22.3.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

From the course folder run `python 22-recommender-systems/03-deep-learning-for-recommendations/examples/22.3.py`. The [complete program](examples/22.3.py) also writes the displayed figure.

```python
import numpy as np
user=np.array([1.,0.])
item_vectors=np.array([[.8,.2],[.1,.9],[.6,.4]])
scores=item_vectors@user
values=scores.tolist()
labels=['Item A','Item B','Cold-start item E']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.8, 0.1, 0.6]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<a id="quiz-22-3"></a>

## Practical quiz

> [!TIP]
> Use user embedding [0,1]. Compute each dot-product score and the highest item. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.3.md) · [Fresh retry](practice/22.3.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 22.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 4 of 9 in this chapter**
> 📍 Course step 378 of 579 · Current lesson 22.3
>
> **[Next → 22.4 Measure what candidate generation leaves out](../04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out)**
>
> [← Previous · 22.2 Compare a popularity score and content similarity](../02-classical-approaches/README.md#compare-a-popularity-score-and-content-similarity)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-3)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/03-deep-learning-for-recommendations/figures/22.3.png)

<!-- learning-navigation: end 22.3 bottom -->
