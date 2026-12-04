<!-- node-id: 3.4; role: topic -->
# Update an uncertain success rate
<!-- learning-navigation: start 3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 16 of 18 in this chapter**
> 📍 Course step 62 of 579 · Current lesson 3.4
>
> **[Next → 3.5 Compare like with like](../05-causal-inference-optional-advanced/README.md#compare-like-with-like)**
>
> [← Previous · 3.3.6 Find where experiment records disappear](../03-inferential-statistics/06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-4)

<!-- learning-navigation: end 3.4 top -->

Before observing outcomes choose a beta prior with shape values 1 and 1. It puts equal density across possible success probabilities from zero to one. Record three successes and one failure. In this beta-binomial model, add successes to the first shape and failures to the second. The posterior mean is 4 divided by 6. The prior strength matters especially when observations are scarce. This interpretation assumes a stable success probability and conditionally independent trials.

![Update prior shapes. Before: (1, 1); Data: 3 yes, 1 no; After: (4, 2). Posterior mean = 4 / (4 + 2).](../../assets/figures/03-probability-and-statistics/04-bayesian-statistics/figures/3-4.png)

From the course folder, run `python 03-probability-and-statistics/04-bayesian-statistics/examples/3-4.py`. [Open the script](examples/3-4.py).

```python
successes, failures = 3, 1
a, b = 1+successes, 1+failures
print(a,b)
print(round(a/(a+b),3))
```

Expected output

```text
4 2
0.667
```

<a id="quiz-3-4"></a>

## Practical quiz

> [!TIP]
> Start with beta(2,2). Observe four failures and no successes. Give the posterior and mean. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Posterior mean = 4 / (4 + 2). Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-4.md) · [Fresh retry](practice/3-4.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

[Posterior credible intervals and an optimized variational approximation](../../docs/foundation-depth-workshop.md#foundation-credible)
<!-- learning-navigation: start 3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 16 of 18 in this chapter**
> 📍 Course step 62 of 579 · Current lesson 3.4
>
> **[Next → 3.5 Compare like with like](../05-causal-inference-optional-advanced/README.md#compare-like-with-like)**
>
> [← Previous · 3.3.6 Find where experiment records disappear](../03-inferential-statistics/06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-4)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/04-bayesian-statistics/figures/3-4.png)

<!-- learning-navigation: end 3.4 bottom -->
