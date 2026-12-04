<!-- node-id: 3.1.5; role: section -->
# Average within and across routes
<!-- learning-navigation: start 3.1.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 7 of 18 in this chapter**
> 📍 Course step 53 of 579 · Current lesson 3.1.5
>
> **[Next → 3.2 Choose a summary that fits the question](../02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question)**
>
> [← Previous · 3.1.4 Compare individual outcomes with sample means](04-limit-theorems.md#compare-individual-outcomes-with-sample-means)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1-5)

<!-- learning-navigation: end 3.1.5 top -->

Two local trips take two and four minutes. Two express trips take six and eight. Within each route type, estimate the expected time by averaging: three or seven. Both groups are equally common, giving an overall mean of five. Each group's within variance is one. The variance of the two group means is four. Their sum recovers total variance five.

![Route and time in minutes. Local: 2, 4; Express: 6, 8. Within-route means are 3 and 7 minutes.](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-5.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1-5.py`. [Open the script](examples/3-1-5.py).

```python
from statistics import mean, pvariance
groups = [[2, 4], [6, 8]]
centers = [mean(g) for g in groups]
print(centers, mean(centers))
print(mean(pvariance(g) for g in groups) + pvariance(centers))
```

Expected output

```text
[3, 7] 5
5
```

<a id="quiz-3-1-5"></a>

## Practical quiz

> [!TIP]
> Replace the express times with 8 and 10. Report mean and both variance contributions. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Within-route means are 3 and 7 minutes. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1-5.md) · [Fresh retry](practice/3-1-5.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)
<!-- learning-navigation: start 3.1.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 7 of 18 in this chapter**
> 📍 Course step 53 of 579 · Current lesson 3.1.5
>
> **[Next → 3.2 Choose a summary that fits the question](../02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question)**
>
> [← Previous · 3.1.4 Compare individual outcomes with sample means](04-limit-theorems.md#compare-individual-outcomes-with-sample-means)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1-5)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-5.png)

<!-- learning-navigation: end 3.1.5 bottom -->
