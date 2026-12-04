<!-- node-id: 34.1; role: topic -->
# Uncertainty and Decisions
<!-- learning-navigation: start 34.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 2 of 13 in this chapter**
> 📍 Course step 518 of 579 · Current lesson 34.1
>
> **[Next → 34.1.1 Distinguish Probability, Intervals and Abstention](01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention)**
>
> [← Previous · 34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-1)

<!-- learning-navigation: end 34.1 top -->

**When should a sorting machine ask for help?** A prediction of 0.6 means the model assigns 60% probability to the named class. Suppose the cost of a wrong automatic decision is ten points and review costs two. For this binary decision the expected automatic error cost is ten times the probability of choosing incorrectly. Assume review always resolves the case correctly.

![p = 0.6 gives review.](../../assets/figures/34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/figures/34-1.png)

Follow the input into the calculation. Review capacity can limit how often an otherwise attractive referral is possible.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/examples/34-1.py`. [Open the script](examples/34-1.py).

```python
p = 0.6
print('review' if 10*min(p,1-p)>2 else 'automatic')
```

Expected output

```text
review
```

<a id="quiz-34-1"></a>

## Practical quiz

> [!TIP]
> Change `p` to `0.95`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-1.md) · [Fresh retry](practice/34-1.md). Move on when you can justify your output on a new case.

- [34.1.1 Distinguish Probability, Intervals and Abstention](01-distinguish-probability-intervals-and-abstention.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 34.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 2 of 13 in this chapter**
> 📍 Course step 518 of 579 · Current lesson 34.1
>
> **[Next → 34.1.1 Distinguish Probability, Intervals and Abstention](01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention)**
>
> [← Previous · 34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-1)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/figures/34-1.png)

<!-- learning-navigation: end 34.1 bottom -->
