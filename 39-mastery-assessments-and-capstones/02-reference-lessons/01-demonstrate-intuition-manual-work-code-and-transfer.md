<!-- node-id: 39.2.1; role: section -->
# Demonstrate Intuition, Manual Work, Code and Transfer
<!-- learning-navigation: start 39.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 5 of 10 in this chapter**
> 📍 Course step 562 of 579 · Current lesson 39.2.1
>
> **[Next → 39.3 Required Capstones](../03-required-capstones/README.md#required-capstones)**
>
> [← Previous · 39.2 Reference Lessons](README.md#reference-lessons)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-2-1)

<!-- learning-navigation: end 39.2.1 top -->

**Can you transfer an explanation to new costs?** A false alarm costs one staff-minute and a missed case costs four. Before programming, draw the confusion counts for a proposed decision rule. Translate counts to minutes, then change one cost and decide whether the preferred rule changes.

![miss_cost = 4 gives A 7 B 9.](../../assets/figures/39-mastery-assessments-and-capstones/02-reference-lessons/figures/39-2-1.png)

Follow the input into the calculation. Choose the lower total. With miss cost two the policies tie, so a separate operational preference can break the tie.

From the course folder run `python 39-mastery-assessments-and-capstones/02-reference-lessons/examples/39-2-1.py`. [Open the script](examples/39-2-1.py).

```python
miss_cost = 4
print('A',3+miss_cost,'B',1+2*miss_cost)
```

Expected output

```text
A 7 B 9
```

<a id="quiz-39-2-1"></a>

## Practical quiz

> [!TIP]
> Change `miss_cost` to `1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-2-1.md) · [Fresh retry](practice/39-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)


## Demonstrate the four reference skills

Use each lesson's fixture, diagram, executable example and new-input exercise. Keep the handwritten prediction and the observed result beside each other.

| Skill | Demonstration | Transfer question |
|---|---|---|
| Conceptual | [Prediction-time leakage](../../09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/README.md) | Would the feature still be available if the decision moved one day earlier? |
| Mathematical | [Solve a small prediction system](../../02-mathematical-foundations/01-linear-algebra/04-solve-a-small-prediction-system.md) | What changes if two features are nearly proportional? |
| Implementation | [Min–max scaling](../../08-feature-engineering-and-feature-selection/02-scaling-and-transformation/01-test-min-max-scaling-beyond-its-fitted-endpoints.md) and [one-hot encoding](../../08-feature-engineering-and-feature-selection/01-categorical-encoding/README.md) | Predict the output for a value above the fitted maximum and a category absent during fit. |
| Engineering | [Actual malformed HTTP request and failed model reload](../../projects/pre-call/serving.md) | Which response proves the approved artifact is still serving after the rejection? |

**Worked transfer answers.** Reject a field that arrives after the new cutoff. Nearly proportional columns make individual fitted coefficients unstable. A min–max value above the training maximum exceeds one unless clipping was enabled; the displayed one-hot encoder with ignored unknowns produces an all-zero category block. For recovery, send the same valid payload after rejecting the candidate and compare its version and prediction with the approved response.
<!-- learning-navigation: start 39.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 5 of 10 in this chapter**
> 📍 Course step 562 of 579 · Current lesson 39.2.1
>
> **[Next → 39.3 Required Capstones](../03-required-capstones/README.md#required-capstones)**
>
> [← Previous · 39.2 Reference Lessons](README.md#reference-lessons)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-2-1)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/02-reference-lessons/figures/39-2-1.png)

<!-- learning-navigation: end 39.2.1 bottom -->
