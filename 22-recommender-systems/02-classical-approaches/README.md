<!-- node-id: 22.2; role: topic -->
# Compare a popularity score and content similarity
<!-- learning-navigation: start 22.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 3 of 9 in this chapter**
> 📍 Course step 377 of 579 · Current lesson 22.2
>
> **[Next → 22.3 Inspect a two-tower retrieval score](../03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score)**
>
> [← Previous · 22.1 Distinguish a missing interaction from a rejection](../01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-2)

<!-- learning-navigation: end 22.2 top -->

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Popularity counts past interactions and supplies a required simple baseline. Content filtering compares declared item features with a user profile. Collaborative filtering draws on similar users or items using cosine or centered correlation. Matrix factorization learns user and item vectors under an observed-data objective. SVD-style and ALS methods differ in objective, constraints and missing-data treatment. Implicit ALS uses preference and confidence assumptions. Factorization machines express pairwise feature interactions. A hybrid must state how its signals are fitted and combined.

![Compare a popularity score and content similarity. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/02-classical-approaches/figures/22.2.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

From the course folder run `python 22-recommender-systems/02-classical-approaches/examples/22.2.py`. The [complete program](examples/22.2.py) also writes the displayed figure.

```python
from collections import Counter
import numpy as np
training=['A','B','A','C','B']
popularity=Counter(training)
profile=np.array([1.,0.])
items={'A':np.array([.8,.2]),'B':np.array([.1,.9]),'E':np.array([.6,.4])}
content={name:float(profile@vector/(np.linalg.norm(profile)*np.linalg.norm(vector))) for name,vector in items.items()}
print('training popularity',dict(sorted(popularity.items())))
values=list(content.values())
labels=list(content)
print([round(float(v),6) for v in values])
```

Expected output

```text
training popularity {'A': 2, 'B': 2, 'C': 1}
[0.970143, 0.110432, 0.83205]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<a id="quiz-22-2"></a>

## Practical quiz

> [!TIP]
> Use profile [0,1] with the same item features. Which item has greatest cosine similarity? Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.2.md) · [Fresh retry](practice/22.2.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 22.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 3 of 9 in this chapter**
> 📍 Course step 377 of 579 · Current lesson 22.2
>
> **[Next → 22.3 Inspect a two-tower retrieval score](../03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score)**
>
> [← Previous · 22.1 Distinguish a missing interaction from a rejection](../01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-2)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/02-classical-approaches/figures/22.2.png)

<!-- learning-navigation: end 22.2 bottom -->
