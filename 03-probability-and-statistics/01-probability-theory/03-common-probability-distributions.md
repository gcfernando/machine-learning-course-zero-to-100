<!-- node-id: 3.1.3; role: section -->
# Choose a count model
<!-- learning-navigation: start 3.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 5 of 18 in this chapter**
> 📍 Course step 51 of 579 · Current lesson 3.1.3
>
> **[Next → 3.1.4 Compare individual outcomes with sample means](04-limit-theorems.md#compare-individual-outcomes-with-sample-means)**
>
> [← Previous · 3.1.2 Read a distribution as a table](02-random-variables.md#read-a-distribution-as-a-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1-3)

<!-- learning-navigation: end 3.1.3 top -->

A box contains three independently packed items. Each has a one-half chance of a red label. A single yes/no result is Bernoulli. Counting successes across three fixed trials gives a binomial model. List all eight equally likely sequences. Three have exactly two red labels. Counts of arrivals in a fixed interval need a different assumption: a Poisson model posits independent increments and a constant event rate in this simple setting.

![Patterns with exactly two reds. 011; 101; 110. 3 qualifying patterns among 8 equally likely patterns](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-3.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1-3.py`. [Open the script](examples/3-1-3.py).

```python
from itertools import product
trials = list(product([0, 1], repeat=3))
hits = sum(sum(row)==2 for row in trials)
print(hits, len(trials))
print(hits / len(trials))
```

Expected output

```text
3 8
0.375
```

<a id="quiz-3-1-3"></a>

## Practical quiz

> [!TIP]
> Change to four items. Compute the chance of exactly two red labels. Explain when the binomial assumption could fail. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

3 qualifying patterns among 8 equally likely patterns Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1-3.md) · [Fresh retry](practice/3-1-3.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 5 of 18 in this chapter**
> 📍 Course step 51 of 579 · Current lesson 3.1.3
>
> **[Next → 3.1.4 Compare individual outcomes with sample means](04-limit-theorems.md#compare-individual-outcomes-with-sample-means)**
>
> [← Previous · 3.1.2 Read a distribution as a table](02-random-variables.md#read-a-distribution-as-a-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1-3)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-3.png)

<!-- learning-navigation: end 3.1.3 bottom -->
