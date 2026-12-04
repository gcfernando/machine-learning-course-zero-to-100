<!-- node-id: 3.3.5; role: section -->
# Choose the randomization unit
<!-- learning-navigation: start 3.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 14 of 18 in this chapter**
> 📍 Course step 60 of 579 · Current lesson 3.3.5
>
> **[Next → 3.3.6 Find where experiment records disappear](06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear)**
>
> [← Previous · 3.3.4 Check what interval coverage means](04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-5)

<!-- learning-navigation: end 3.3.5 top -->

A new routing rule affects the entire van. Randomizing parcels within a van would mix the two treatments. Randomize vans and count independent units at the van level. Suppose two vans under each treatment carry 5 and 15 parcels. Forty parcels produce four randomized units. Fix the time horizon, minimum useful improvement, safety guardrail and stopping date before outcomes arrive.

![Vans assigned to the two treatments. A: van 1 (5); A: van 2 (15); B: van 3 (5); B: van 4 (15). Parentheses show parcels; only four vans received assignments.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-5.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-5.py`. [Open the script](examples/3-3-5.py).

```python
loads = [[5, 15], [5, 15]]
print(sum(len(arm) for arm in loads), 'vans')
print(sum(sum(arm) for arm in loads), 'parcels')
```

Expected output

```text
4 vans
40 parcels
```

<a id="quiz-3-3-5"></a>

## Practical quiz

> [!TIP]
> A four-depot experiment has 50 drivers per depot and assigns treatment by depot. Report the independent assignment count and one interference risk. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Parentheses show parcels; only four vans received assignments. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-5.md) · [Fresh retry](practice/3-3-5.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 14 of 18 in this chapter**
> 📍 Course step 60 of 579 · Current lesson 3.3.5
>
> **[Next → 3.3.6 Find where experiment records disappear](06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear)**
>
> [← Previous · 3.3.4 Check what interval coverage means](04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-5)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-5.png)

<!-- learning-navigation: end 3.3.5 bottom -->
