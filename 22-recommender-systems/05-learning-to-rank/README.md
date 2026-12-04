<!-- node-id: 22.5; role: topic -->
# State whether the objective scores items or orders
<!-- learning-navigation: start 22.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 6 of 9 in this chapter**
> 📍 Course step 380 of 579 · Current lesson 22.5
>
> **[Next → 22.6 Read a ranking metric with its denominator](../06-evaluation/README.md#read-a-ranking-metric-with-its-denominator)**
>
> [← Previous · 22.4 Measure what candidate generation leaves out](../04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-5)

<!-- learning-navigation: end 22.5 top -->

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Pointwise losses fit per-item outcomes. Pairwise losses favor a preferred item over another. Listwise procedures use list structure or metric-related effects. LambdaMART is a boosted-tree ranking approach using gradient weighting related to ranking improvements. Its training groups must match query/user contexts. Pair construction and negative sampling from exposure logs can introduce bias if unexposed items are treated as observed negatives.

![State whether the objective scores items or orders. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/05-learning-to-rank/figures/22.5.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

From the course folder run `python 22-recommender-systems/05-learning-to-rank/examples/22.5.py`. The [complete program](examples/22.5.py) also writes the displayed figure.

```python
from math import log,exp
score_difference=[2.,-2.]
values=[log(1+exp(-d)) for d in score_difference]
labels=['Relevant item ahead by two','Relevant item behind by two']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.126928, 2.126928]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<a id="quiz-22-5"></a>

## Practical quiz

> [!TIP]
> Calculate the pairwise logistic loss for differences one and minus one. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.5.md) · [Fresh retry](practice/22.5.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 22.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 6 of 9 in this chapter**
> 📍 Course step 380 of 579 · Current lesson 22.5
>
> **[Next → 22.6 Read a ranking metric with its denominator](../06-evaluation/README.md#read-a-ranking-metric-with-its-denominator)**
>
> [← Previous · 22.4 Measure what candidate generation leaves out](../04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-5)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/05-learning-to-rank/figures/22.5.png)

<!-- learning-navigation: end 22.5 bottom -->
