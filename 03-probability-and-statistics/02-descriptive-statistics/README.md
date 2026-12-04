<!-- node-id: 3.2; role: topic -->
# Choose a summary that fits the question
<!-- learning-navigation: start 3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 8 of 18 in this chapter**
> 📍 Course step 54 of 579 · Current lesson 3.2
>
> **[Next → 3.3 Infer from a sample](../03-inferential-statistics/README.md#infer-from-a-sample)**
>
> [← Previous · 3.1.5 Average within and across routes](../01-probability-theory/05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-2)

<!-- learning-navigation: end 3.2 top -->

A bowl of five delivery times contains 2, 2, 3, 4 and 19 minutes. Most customers waited under five minutes. Sorting puts 3 in the middle; 2 occurs most often. Summing to 30 and dividing by five gives a mean of 6 minutes. The largest value stretches the right tail. The median of absolute distances from 3 measures typical spread and stays small. Use mean time when estimating total staffing minutes, and report a percentile as well when long waits matter.

![Sorted times in minutes. 2; 2; 3; 4; 19. The third observation is the median; the last lengthens the right tail.](../../assets/figures/03-probability-and-statistics/02-descriptive-statistics/figures/3-2.png)

From the course folder, run `python 03-probability-and-statistics/02-descriptive-statistics/examples/3-2.py`. [Open the script](examples/3-2.py).

```python
from statistics import mean, median, mode
times = [2, 2, 3, 4, 19]
center = median(times)
print(mean(times), center, mode(times))
print(max(times)-min(times), median(abs(x-center) for x in times))
```

Expected output

```text
6 3 2
17 1
```

Skewness measures asymmetry. Heavy tails affect kurtosis, whose usual and excess conventions differ by three. [NIST discussion](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35b.htm)

<a id="quiz-3-2"></a>

## Practical quiz

> [!TIP]
> Change 19 to 29. Which summaries change and by how much? Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The third observation is the median; the last lengthens the right tail. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-2.md) · [Fresh retry](practice/3-2.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 8 of 18 in this chapter**
> 📍 Course step 54 of 579 · Current lesson 3.2
>
> **[Next → 3.3 Infer from a sample](../03-inferential-statistics/README.md#infer-from-a-sample)**
>
> [← Previous · 3.1.5 Average within and across routes](../01-probability-theory/05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-2)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/02-descriptive-statistics/figures/3-2.png)

<!-- learning-navigation: end 3.2 bottom -->
