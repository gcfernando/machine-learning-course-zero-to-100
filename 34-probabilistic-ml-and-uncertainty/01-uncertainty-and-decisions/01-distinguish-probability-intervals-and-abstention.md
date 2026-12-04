<!-- node-id: 34.1.1; role: section -->
# Distinguish Probability, Intervals and Abstention
<!-- learning-navigation: start 34.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 3 of 13 in this chapter**
> 📍 Course step 519 of 579 · Current lesson 34.1.1
>
> **[Next → 34.2 Probabilistic Regression](../02-probabilistic-regression/README.md#probabilistic-regression)**
>
> [← Previous · 34.1 Uncertainty and Decisions](README.md#uncertainty-and-decisions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-1-1)

<!-- learning-navigation: end 34.1.1 top -->

**What happens to observed risk when the system abstains?** Order four cases by confidence. Their correctness indicators are 1,1,0,1. Retaining only a prefix trades coverage against the observed fraction of errors among accepted decisions. A predictive interval describes a future observation. A credible interval gives a posterior probability statement about an unknown quantity. Frequentist confidence describes a procedure under repeated sampling.

![keep = 4 gives 1.0 0.25.](../../assets/figures/34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/figures/34-1-1.png)

Follow the input into the calculation. Risk can rise for an intermediate cutoff on a small sample. At zero accepted cases, coverage is zero and accepted-case risk is undefined, represented by None. Freeze decisions on a policy cohort and evaluate later.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/examples/34-1-1.py`. [Open the script](examples/34-1-1.py).

```python
keep = 4
assert isinstance(keep,int) and 0 <= keep <= 4
correct=[1,1,0,1][:keep]
risk = round(1-sum(correct)/keep,3) if keep else None
print(keep/4,risk)
```

Expected output

```text
1.0 0.25
```

<a id="quiz-34-1-1"></a>

## Practical quiz

> [!TIP]
> Change `keep` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-1-1.md) · [Fresh retry](practice/34-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 34.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 3 of 13 in this chapter**
> 📍 Course step 519 of 579 · Current lesson 34.1.1
>
> **[Next → 34.2 Probabilistic Regression](../02-probabilistic-regression/README.md#probabilistic-regression)**
>
> [← Previous · 34.1 Uncertainty and Decisions](README.md#uncertainty-and-decisions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-1-1)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/figures/34-1-1.png)

<!-- learning-navigation: end 34.1.1 bottom -->
