<!-- node-id: 22.6; role: topic -->
# Read a ranking metric with its denominator
<!-- learning-navigation: start 22.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 7 of 9 in this chapter**
> 📍 Course step 381 of 579 · Current lesson 22.6
>
> **[Next → 22.6.1 Audit an exposure-aware popularity policy](01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy)**
>
> [← Previous · 22.5 State whether the objective scores items or orders](../05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-6)

<!-- learning-navigation: end 22.6 top -->

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Precision@k counts relevant items among k returned slots, while Recall@k divides by the declared relevant-item set. MAP averages per-query average precision under a stated truncation convention; MRR uses the reciprocal first relevant rank. NDCG discounts gain by position and divides by the best possible gain for the same candidate labels. A hit rate records any relevant result. Coverage, diversity, novelty and serendipity answer different questions. Popularity, position and exposure bias affect which outcomes are visible. A/B tests and interleaving need randomized assignment, logging and appropriate unit-level analysis.

![Read a ranking metric with its denominator. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/06-evaluation/figures/22.6.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

From the course folder run `python 22-recommender-systems/06-evaluation/examples/22.6.py`. The [complete program](examples/22.6.py) also writes the displayed figure.

```python
from math import log2
relevance=[0,1,1]
k=2
precision=sum(relevance[:k])/k
recall=sum(relevance[:k])/sum(relevance)
rr=1/(relevance.index(1)+1)
dcg=sum(r/log2(i+2) for i,r in enumerate(relevance[:k]))
ideal=sum(r/log2(i+2) for i,r in enumerate(sorted(relevance,reverse=True)[:k]))
values=[precision,recall,rr,dcg/ideal]
labels=['Precision@2','Recall@2','Reciprocal rank','NDCG@2']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.5, 0.5, 0.5, 0.386853]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<a id="quiz-22-6"></a>

## Practical quiz

> [!TIP]
> Use relevance [1,0,1] with k two. Compute precision, recall and reciprocal rank. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.6.md) · [Fresh retry](practice/22.6.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [22.6.1 Audit an exposure-aware popularity policy](01-audit-an-exposure-aware-popularity-policy.md)
<!-- learning-navigation: start 22.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 7 of 9 in this chapter**
> 📍 Course step 381 of 579 · Current lesson 22.6
>
> **[Next → 22.6.1 Audit an exposure-aware popularity policy](01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy)**
>
> [← Previous · 22.5 State whether the objective scores items or orders](../05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-6)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/06-evaluation/figures/22.6.png)

<!-- learning-navigation: end 22.6 bottom -->
