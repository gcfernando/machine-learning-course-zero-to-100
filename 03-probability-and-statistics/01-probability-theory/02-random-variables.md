<!-- node-id: 3.1.2; role: section -->
# Read a distribution as a table
<!-- learning-navigation: start 3.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 4 of 18 in this chapter**
> 📍 Course step 50 of 579 · Current lesson 3.1.2
>
> **[Next → 3.1.3 Choose a count model](03-common-probability-distributions.md#choose-a-count-model)**
>
> [← Previous · 3.1.1 Reverse a conditional probability](01-fundamentals.md#reverse-a-conditional-probability)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1-2)

<!-- learning-navigation: end 3.1.2 top -->

Four equally likely shifts receive 0, 0, 1 or 3 orders. A random variable assigns the shift its numerical count. The probability mass at zero is two quarters. The cumulative probability at one includes zero and one: three quarters. The expected count is one. Squared deviations from one are 1, 1, 0 and 4, averaging 1.5 orders squared. For a continuous waiting time, probability comes from an interval's area under a density curve.

![One count per shift. 0; 0; 1; 3. Three of the four counts are at most 1.](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-2.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1-2.py`. [Open the script](examples/3-1-2.py).

```python
counts = [0, 0, 1, 3]
average = sum(counts) / len(counts)
print(average)
print(sum(x <= 1 for x in counts) / len(counts))
print(sum((x-average)**2 for x in counts) / len(counts))
```

Expected output

```text
1.0
0.75
1.5
```

<a id="quiz-3-1-2"></a>

## Practical quiz

> [!TIP]
> Use 0, 1, 1, 2. Report the mean, probability at one, cumulative probability through one and variance. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Three of the four counts are at most 1. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1-2.md) · [Fresh retry](practice/3-1-2.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 4 of 18 in this chapter**
> 📍 Course step 50 of 579 · Current lesson 3.1.2
>
> **[Next → 3.1.3 Choose a count model](03-common-probability-distributions.md#choose-a-count-model)**
>
> [← Previous · 3.1.1 Reverse a conditional probability](01-fundamentals.md#reverse-a-conditional-probability)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1-2)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-2.png)

<!-- learning-navigation: end 3.1.2 bottom -->
