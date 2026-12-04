<!-- node-id: 3.1.1; role: section -->
# Reverse a conditional probability
<!-- learning-navigation: start 3.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 3 of 18 in this chapter**
> 📍 Course step 49 of 579 · Current lesson 3.1.1
>
> **[Next → 3.1.2 Read a distribution as a table](02-random-variables.md#read-a-distribution-as-a-table)**
>
> [← Previous · 3.1 Count possible outcomes](README.md#count-possible-outcomes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1-1)

<!-- learning-navigation: end 3.1.1 top -->

Twenty batches contain two damaged ones. Both damaged batches trigger an alarm, as do three intact batches. Among the five alarmed batches, only two are damaged. The probability of an alarm given damage is one. The probability of damage given an alarm is two fifths. Bayes' rule changes which population you divide by. Independent events keep the same probability after conditioning; conditional independence requires that property inside each stated group.

![Follow the alarmed batches. 2 damaged; 3 intact. Among the 5 alarms, 2 batches are damaged.](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-1.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1-1.py`. [Open the script](examples/3-1-1.py).

```python
damaged = 2
false_alarms = 3
print(damaged / 20)
print(damaged / (damaged + false_alarms))
```

Expected output

```text
0.1
0.4
```

<a id="quiz-3-1-1"></a>

## Practical quiz

> [!TIP]
> Out of 40 batches, four are damaged, three of those alarm and six intact batches alarm. What share of alarms signal damage? How many damaged batches escaped detection? Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Among the 5 alarms, 2 batches are damaged. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1-1.md) · [Fresh retry](practice/3-1-1.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 3 of 18 in this chapter**
> 📍 Course step 49 of 579 · Current lesson 3.1.1
>
> **[Next → 3.1.2 Read a distribution as a table](02-random-variables.md#read-a-distribution-as-a-table)**
>
> [← Previous · 3.1 Count possible outcomes](README.md#count-possible-outcomes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1-1)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-1.png)

<!-- learning-navigation: end 3.1.1 bottom -->
