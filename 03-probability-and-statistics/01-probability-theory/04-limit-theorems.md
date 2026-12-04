<!-- node-id: 3.1.4; role: section -->
# Compare individual outcomes with sample means
<!-- learning-navigation: start 3.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 6 of 18 in this chapter**
> 📍 Course step 52 of 579 · Current lesson 3.1.4
>
> **[Next → 3.1.5 Average within and across routes](05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes)**
>
> [← Previous · 3.1.3 Choose a count model](03-common-probability-distributions.md#choose-a-count-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1-4)

<!-- learning-navigation: end 3.1.4 top -->

Can one fair coin toss be very far from one half? Always: its value is zero or one. Repeated independent tosses average out. Across all sixteen possibilities for four tosses, the mean can be 0, 0.25, 0.5, 0.75 or 1. Six sequences give exactly 0.5. The law of large numbers explains concentration near the expectation. The central limit theorem describes the scaled fluctuations under conditions such as independent identically distributed trials with finite variance.

![Distribution of four-toss sample means. 0 : 1 way; 0.25 : 4; 0.5 : 6; 0.75 : 4; 1 : 1. Center and tails have different numbers of equally likely sequences.](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-4.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1-4.py`. [Open the script](examples/3-1-4.py).

```python
from itertools import product
from statistics import pvariance
for n in [1, 4]:
    means = [sum(x)/n for x in product([0,1],repeat=n)]
    print(n, pvariance(means))
```

Expected output

```text
1 0.25
4 0.0625
```

<a id="quiz-3-1-4"></a>

## Practical quiz

> [!TIP]
> Enumerate two tosses. Predict the variance of their mean before running. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Center and tails have different numbers of equally likely sequences. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1-4.md) · [Fresh retry](practice/3-1-4.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 6 of 18 in this chapter**
> 📍 Course step 52 of 579 · Current lesson 3.1.4
>
> **[Next → 3.1.5 Average within and across routes](05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes)**
>
> [← Previous · 3.1.3 Choose a count model](03-common-probability-distributions.md#choose-a-count-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1-4)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-4.png)

<!-- learning-navigation: end 3.1.4 bottom -->
