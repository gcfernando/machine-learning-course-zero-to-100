<!-- node-id: 3.1; role: topic -->
# Count possible outcomes
<!-- learning-navigation: start 3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 2 of 18 in this chapter**
> 📍 Course step 48 of 579 · Current lesson 3.1
>
> **[Next → 3.1.1 Reverse a conditional probability](01-fundamentals.md#reverse-a-conditional-probability)**
>
> [← Previous · 3 Probability and statistics](../README.md#probability-and-statistics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1)

<!-- learning-navigation: end 3.1 top -->

If you pick one of four equally likely tickets marked A, A, B and C, how often should A appear? Circle both A tickets. Two of four tickets qualify. The probability is two divided by four. Counting distinct letters instead would silently change the experiment.

![Tickets drawn with equal chance. A; A; B; C. 2 tickets marked A / 4 tickets in the bowl](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1.py`. [Open the script](examples/3-1.py).

```python
tickets = ['A', 'A', 'B', 'C']
favorable = tickets.count('A')
print(favorable, len(tickets))
print(favorable / len(tickets))
```

Expected output

```text
2 4
0.5
```

<a id="quiz-3-1"></a>

## Practical quiz

> [!TIP]
> Use A, B, B, B and C. Find the chance of B and explain the denominator. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

2 tickets marked A / 4 tickets in the bowl Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1.md) · [Fresh retry](practice/3-1.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 2 of 18 in this chapter**
> 📍 Course step 48 of 579 · Current lesson 3.1
>
> **[Next → 3.1.1 Reverse a conditional probability](01-fundamentals.md#reverse-a-conditional-probability)**
>
> [← Previous · 3 Probability and statistics](../README.md#probability-and-statistics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1.png)

<!-- learning-navigation: end 3.1 bottom -->
