<!-- node-id: 3.3; role: topic -->
# Infer from a sample
<!-- learning-navigation: start 3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 9 of 18 in this chapter**
> 📍 Course step 55 of 579 · Current lesson 3.3
>
> **[Next → 3.3.1 Correct an uneven sample](01-sampling-and-estimation.md#correct-an-uneven-sample)**
>
> [← Previous · 3.2 Choose a summary that fits the question](../02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3)

<!-- learning-navigation: end 3.3 top -->

A dispatch manager samples four shifts. One had a missed pickup. The observed miss fraction is one quarter. If the shifts were sampled fairly, the fraction estimates a population quantity. Four shifts still leave considerable uncertainty. If a team records only complaints, even a large sample can give a biased answer.

![Four sampled shifts. On time; On time; Missed; On time. One missed pickup among four sampled shifts.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3.py`. [Open the script](examples/3-3.py).

```python
misses = [0, 0, 1, 0]
print(sum(misses), len(misses))
print(sum(misses)/len(misses))
```

Expected output

```text
1 4
0.25
```

<a id="quiz-3-3"></a>

## Practical quiz

> [!TIP]
> A sample of eight shifts contains two misses. Compare it with the worked sample. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

One missed pickup among four sampled shifts. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3.md) · [Fresh retry](practice/3-3.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 9 of 18 in this chapter**
> 📍 Course step 55 of 579 · Current lesson 3.3
>
> **[Next → 3.3.1 Correct an uneven sample](01-sampling-and-estimation.md#correct-an-uneven-sample)**
>
> [← Previous · 3.2 Choose a summary that fits the question](../02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3.png)

<!-- learning-navigation: end 3.3 bottom -->
