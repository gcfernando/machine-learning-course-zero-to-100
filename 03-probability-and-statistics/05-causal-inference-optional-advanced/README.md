<!-- node-id: 3.5; role: topic -->
# Compare like with like
<!-- learning-navigation: start 3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 17 of 18 in this chapter**
> 📍 Course step 63 of 579 · Current lesson 3.5
>
> **[Next → 3.5.1 Check identification before fitting](01-identification-estimation-and-sensitivity.md#check-identification-before-fitting)**
>
> [← Previous · 3.4 Update an uncertain success rate](../04-bayesian-statistics/README.md#update-an-uncertain-success-rate)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-5)

<!-- learning-navigation: end 3.5 top -->

Do trained packers make fewer errors? A shift manager assigns training mainly to the harder night shift. Raw rates combine shift difficulty with training. Imagine errors per 100 trained versus untrained jobs of 10 versus 15 in daylight and 30 versus 35 at night. Standardize both treatments to the same mix of shifts. For half day and half night, trained jobs average 20 errors per 100 and untrained jobs 25. An observational comparison still needs all relevant common causes measured and comparable groups.

![Errors per hundred jobs. Day: 10 vs 15; Night: 30 vs 35. Change the shift mix for both groups together.](../../assets/figures/03-probability-and-statistics/05-causal-inference-optional-advanced/figures/3-5.png)

From the course folder, run `python 03-probability-and-statistics/05-causal-inference-optional-advanced/examples/3-5.py`. [Open the script](examples/3-5.py).

```python
trained = [0.10,0.30]
untrained = [0.15,0.35]
print(sum(trained)/2, sum(untrained)/2)
print(round(100*(sum(trained)/2-sum(untrained)/2)), 'points')
```

Expected output

```text
0.2 0.25
-5 points
```

<a id="quiz-3-5"></a>

## Practical quiz

> [!TIP]
> Use a target mix of 75% day and 25% night. Report the two expected error rates. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Change the shift mix for both groups together. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-5.md) · [Fresh retry](practice/3-5.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 17 of 18 in this chapter**
> 📍 Course step 63 of 579 · Current lesson 3.5
>
> **[Next → 3.5.1 Check identification before fitting](01-identification-estimation-and-sensitivity.md#check-identification-before-fitting)**
>
> [← Previous · 3.4 Update an uncertain success rate](../04-bayesian-statistics/README.md#update-an-uncertain-success-rate)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-5)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/05-causal-inference-optional-advanced/figures/3-5.png)

<!-- learning-navigation: end 3.5 bottom -->
