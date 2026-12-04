<!-- node-id: 3.3.3; role: section -->
# Measure benefit and a guardrail
<!-- learning-navigation: start 3.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 12 of 18 in this chapter**
> 📍 Course step 58 of 579 · Current lesson 3.3.3
>
> **[Next → 3.3.4 Check what interval coverage means](04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means)**
>
> [← Previous · 3.3.2 Check how surprising a result is](02-hypothesis-testing.md#check-how-surprising-a-result-is)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-3)

<!-- learning-navigation: end 3.3.3 top -->

Suppose 100 customers are assigned to each version of a checkout page. Thirty finish in A and 35 in B. That is a five-percentage-point increase. A separate guardrail tracks complaints. With two complaints in A and six in B, the observed guardrail worsens by four points. Consider uncertainty and the agreed guardrail limit before shipping.

![Outcomes per 100 assigned customers. A: 30 finish; B: 35 finish; A: 2 complain; B: 6 complain. Completion and complaints both rise. Interpret the signs separately.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-3.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-3.py`. [Open the script](examples/3-3-3.py).

```python
for name,a,b in [('completion',30,35),('complaints',2,6)]:
    print(name, round(100*(b/100-a/100)), 'percentage points')
```

Expected output

```text
completion 5 percentage points
complaints 4 percentage points
```

<a id="quiz-3-3-3"></a>

## Practical quiz

> [!TIP]
> With 200 per group, completions are 80 and 90. Complaints are four in each. Compute both changes. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Completion and complaints both rise. Interpret the signs separately. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-3.md) · [Fresh retry](practice/3-3-3.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 12 of 18 in this chapter**
> 📍 Course step 58 of 579 · Current lesson 3.3.3
>
> **[Next → 3.3.4 Check what interval coverage means](04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means)**
>
> [← Previous · 3.3.2 Check how surprising a result is](02-hypothesis-testing.md#check-how-surprising-a-result-is)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-3)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-3.png)

<!-- learning-navigation: end 3.3.3 bottom -->
