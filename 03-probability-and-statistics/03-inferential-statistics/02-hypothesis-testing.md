<!-- node-id: 3.3.2; role: section -->
# Check how surprising a result is
<!-- learning-navigation: start 3.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 11 of 18 in this chapter**
> 📍 Course step 57 of 579 · Current lesson 3.3.2
>
> **[Next → 3.3.3 Measure benefit and a guardrail](03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail)**
>
> [← Previous · 3.3.1 Correct an uneven sample](01-sampling-and-estimation.md#correct-an-uneven-sample)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-2)

<!-- learning-navigation: end 3.3.2 top -->

Prespecify a one-sided test of whether a packing step tends to help. In five independent matched pairs, all five new times beat the old times, with no ties. Under a null in which improvement and worsening signs are equally likely and independent, that happens once among 32 sign sequences. The p-value is the probability of a result at least this extreme under the null. The size of the time saving is a separate question.

![Five pairwise comparisons. Better; Better; Better; Better; Better. One all-improved sequence among 32 possible sign sequences.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-2.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-2.py`. [Open the script](examples/3-3-2.py).

```python
from math import comb
n = 5
improvements = 5
p = sum(comb(n,k) for k in range(improvements,n+1))/2**n
print(p)
```

Expected output

```text
0.03125
```

<a id="quiz-3-3-2"></a>

## Practical quiz

> [!TIP]
> Four of five pairs improve. Compute the one-sided p-value and compare with a prespecified 0.05 threshold. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

One all-improved sequence among 32 possible sign sequences. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-2.md) · [Fresh retry](practice/3-3-2.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 11 of 18 in this chapter**
> 📍 Course step 57 of 579 · Current lesson 3.3.2
>
> **[Next → 3.3.3 Measure benefit and a guardrail](03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail)**
>
> [← Previous · 3.3.1 Correct an uneven sample](01-sampling-and-estimation.md#correct-an-uneven-sample)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-2)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-2.png)

<!-- learning-navigation: end 3.3.2 bottom -->
