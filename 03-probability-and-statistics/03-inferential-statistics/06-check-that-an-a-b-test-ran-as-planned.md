<!-- node-id: 3.3.6; role: section -->
# Find where experiment records disappear
<!-- learning-navigation: start 3.3.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 15 of 18 in this chapter**
> 📍 Course step 61 of 579 · Current lesson 3.3.6
>
> **[Next → 3.4 Update an uncertain success rate](../04-bayesian-statistics/README.md#update-an-uncertain-success-rate)**
>
> [← Previous · 3.3.5 Choose the randomization unit](05-design-a-randomized-experiment.md#choose-the-randomization-unit)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-6)

<!-- learning-navigation: end 3.3.6 top -->

A planned equal split of 1,000 assignments gives an expectation of 500 in each arm. With 620 and 380, each arm differs by 120 from expectation. The Pearson statistic adds squared discrepancies divided by expected counts: 28.8 plus 28.8 gives 57.6. Next consider balanced assignment with 100 missing B exposures. The assignment statistic is zero and still misses the logging defect. Diagnose the earliest faulty step before estimating any effect.

![Track distinct customers. Assigned B: 500; Exposed B: 400; Missing: 100. Balanced assignment can coexist with missing exposure records.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-6.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-6.py`. [Open the script](examples/3-3-6.py).

```python
for a,b,logged_a,logged_b in [(500,500,500,500),(620,380,620,380),(500,500,500,400)]:
    expected = (a+b)/2
    statistic = (a-expected)**2/expected + (b-expected)**2/expected
    print(statistic, a-logged_a, b-logged_b)
```

Expected output

```text
0.0 0 0
57.6 0 0
0.0 0 100
```

Run the [A/A audit](../../projects/data-audit/README.md) to trace actual IDs through each stage.

<a id="quiz-3-3-6"></a>

## Practical quiz

> [!TIP]
> If both groups receive 300 assignments but B logs only 285 exposures, what fails? Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Balanced assignment can coexist with missing exposure records. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-6.md) · [Fresh retry](practice/3-3-6.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.3.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 15 of 18 in this chapter**
> 📍 Course step 61 of 579 · Current lesson 3.3.6
>
> **[Next → 3.4 Update an uncertain success rate](../04-bayesian-statistics/README.md#update-an-uncertain-success-rate)**
>
> [← Previous · 3.3.5 Choose the randomization unit](05-design-a-randomized-experiment.md#choose-the-randomization-unit)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-6)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-6.png)

<!-- learning-navigation: end 3.3.6 bottom -->
