<!-- node-id: 3.3.1; role: section -->
# Correct an uneven sample
<!-- learning-navigation: start 3.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 10 of 18 in this chapter**
> 📍 Course step 56 of 579 · Current lesson 3.3.1
>
> **[Next → 3.3.2 Check how surprising a result is](02-hypothesis-testing.md#check-how-surprising-a-result-is)**
>
> [← Previous · 3.3 Infer from a sample](README.md#infer-from-a-sample)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-1)

<!-- learning-navigation: end 3.3.1 top -->

One out of four inspected weekday trips and three out of four weekend trips run late. Half the sample is weekend traffic. In the actual schedule only one fifth is weekend traffic. Estimate the late fraction within each group, then weight by the target schedule. This works when each inspected group represents its target group and both target groups have sampled trips.

![Weights for the target schedule. Weekday: 80%; Weekend: 20%. Multiply each target share by its own estimated late fraction.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-1.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-1.py`. [Open the script](examples/3-3-1.py).

```python
rates = [1/4, 3/4]
weights = [0.8, 0.2]
print(sum(rates)/2)
print(round(sum(r*w for r,w in zip(rates,weights)), 2))
```

Expected output

```text
0.5
0.35
```

<a id="quiz-3-3-1"></a>

## Practical quiz

> [!TIP]
> Use a target schedule with 60% weekdays and 40% weekends. Calculate its predicted late fraction. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Multiply each target share by its own estimated late fraction. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-1.md) · [Fresh retry](practice/3-3-1.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 10 of 18 in this chapter**
> 📍 Course step 56 of 579 · Current lesson 3.3.1
>
> **[Next → 3.3.2 Check how surprising a result is](02-hypothesis-testing.md#check-how-surprising-a-result-is)**
>
> [← Previous · 3.3 Infer from a sample](README.md#infer-from-a-sample)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-1)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-1.png)

<!-- learning-navigation: end 3.3.1 bottom -->
