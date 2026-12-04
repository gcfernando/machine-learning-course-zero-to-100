<!-- node-id: 39.3.1; role: section -->
# Classical ML and Decision-Making
<!-- learning-navigation: start 39.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 7 of 10 in this chapter**
> 📍 Course step 564 of 579 · Current lesson 39.3.1
>
> **[Next → 39.3.2 Local Production and Monitoring](02-local-production-and-monitoring.md#local-production-and-monitoring)**
>
> [← Previous · 39.3 Required Capstones](README.md#required-capstones)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-3-1)

<!-- learning-navigation: end 39.3.1 top -->

**Does the decision model beat its baseline?** Evaluate both policies on the same held-out cases using a predeclared cost. Lower total cost is preferable in this exercise. Report the paired difference, its units, the split boundary and possible sensitivity to assumptions.

![model_cost = 13 gives 5 minutes saved.](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3-1.png)

Follow the input into the calculation. A negative saving favors the baseline. The project includes the artifact and assumptions required to investigate the difference.

From the course folder run `python 39-mastery-assessments-and-capstones/03-required-capstones/examples/39-3-1.py`. [Open the script](examples/39-3-1.py).

```python
model_cost = 13
baseline=18
print(baseline-model_cost,'minutes saved')
```

Expected output

```text
5 minutes saved
```

<a id="quiz-39-3-1"></a>

## Practical quiz

> [!TIP]
> Change `model_cost` to `18`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-3-1.md) · [Fresh retry](practice/39-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 39.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 7 of 10 in this chapter**
> 📍 Course step 564 of 579 · Current lesson 39.3.1
>
> **[Next → 39.3.2 Local Production and Monitoring](02-local-production-and-monitoring.md#local-production-and-monitoring)**
>
> [← Previous · 39.3 Required Capstones](README.md#required-capstones)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-3-1)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3-1.png)

<!-- learning-navigation: end 39.3.1 bottom -->
