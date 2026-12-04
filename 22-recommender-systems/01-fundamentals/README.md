<!-- node-id: 22.1; role: topic -->
# Distinguish a missing interaction from a rejection
<!-- learning-navigation: start 22.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 2 of 9 in this chapter**
> 📍 Course step 376 of 579 · Current lesson 22.1
>
> **[Next → 22.2 Compare a popularity score and content similarity](../02-classical-approaches/README.md#compare-a-popularity-score-and-content-similarity)**
>
> [← Previous · 22 Recommender systems](../README.md#recommender-systems)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-1)

<!-- learning-navigation: end 22.1 top -->

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Explicit feedback records a rating under its scale. An implicit click or view records an action under a logging policy. An absent interaction can mean unexposed, unseen, unavailable or rejected. A sparse user-item matrix must preserve those meanings. Rating prediction, top-N ranking and next-item prediction have different targets. Cold-start users or items lack the history assumed by a collaborative rule.

![Distinguish a missing interaction from a rejection. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/01-fundamentals/figures/22.1.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

From the course folder run `python 22-recommender-systems/01-fundamentals/examples/22.1.py`. The [complete program](examples/22.1.py) also writes the displayed figure.

```python
import numpy as np
interaction=np.array([[1.,1.,np.nan],[1.,np.nan,1.]])
observed=np.isfinite(interaction)
values=[int(observed.sum()),int((~observed).sum())]
labels=['Observed interactions','Unobserved cells']
print([round(float(v),6) for v in values])
```

Expected output

```text
[4.0, 2.0]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<a id="quiz-22-1"></a>

## Practical quiz

> [!TIP]
> A 3 by 4 matrix has five observed ratings. Compute observed and unobserved cell counts, and explain whether the other cells are negative. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.1.md) · [Fresh retry](practice/22.1.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 22.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 2 of 9 in this chapter**
> 📍 Course step 376 of 579 · Current lesson 22.1
>
> **[Next → 22.2 Compare a popularity score and content similarity](../02-classical-approaches/README.md#compare-a-popularity-score-and-content-similarity)**
>
> [← Previous · 22 Recommender systems](../README.md#recommender-systems)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-1)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/01-fundamentals/figures/22.1.png)

<!-- learning-navigation: end 22.1 bottom -->
