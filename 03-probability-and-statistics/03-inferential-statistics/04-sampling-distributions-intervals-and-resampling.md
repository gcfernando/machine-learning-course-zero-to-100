<!-- node-id: 3.3.4; role: section -->
# Check what interval coverage means
<!-- learning-navigation: start 3.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 13 of 18 in this chapter**
> 📍 Course step 59 of 579 · Current lesson 3.3.4
>
> **[Next → 3.3.5 Choose the randomization unit](05-design-a-randomized-experiment.md#choose-the-randomization-unit)**
>
> [← Previous · 3.3.3 Measure benefit and a guardrail](03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-4)

<!-- learning-navigation: end 3.3.4 top -->

Imagine a population with exactly equal chances of success and failure. Enumerate independent samples of four observations. Use a simple interval centered on the sample proportion with radius one quarter. A sample with zero successes returns [0, 0.25] and misses the true value 0.5. Four successes also misses. Fourteen of sixteen possible samples cover 0.5. Measuring coverage requires repeating the sampling procedure. This example interval has no promised 95% coverage.

![Intervals from four binary trials. 0 successes: miss; 1–3: cover; 4: miss. Only the all-zero and all-one sequences miss 0.5 with radius 0.25.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-4.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-4.py`. [Open the script](examples/3-3-4.py).

```python
from itertools import product
samples = list(product([0,1],repeat=4))
covered = sum(abs(sum(s)/4-0.5)<=0.25 for s in samples)
print(covered, len(samples), covered/len(samples))
```

Expected output

```text
14 16 0.875
```

<a id="quiz-3-3-4"></a>

## Practical quiz

> [!TIP]
> Reduce the radius to zero. How many intervals still cover 0.5? Explain which samples count. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Only the all-zero and all-one sequences miss 0.5 with radius 0.25. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-4.md) · [Fresh retry](practice/3-3-4.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 13 of 18 in this chapter**
> 📍 Course step 59 of 579 · Current lesson 3.3.4
>
> **[Next → 3.3.5 Choose the randomization unit](05-design-a-randomized-experiment.md#choose-the-randomization-unit)**
>
> [← Previous · 3.3.3 Measure benefit and a guardrail](03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-4)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-4.png)

<!-- learning-navigation: end 3.3.4 bottom -->
