<!-- node-id: 38.3.3; role: section -->
# Neuro-Symbolic ML
<!-- learning-navigation: start 38.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 9 of 9 in this chapter**
> 📍 Course step 557 of 579 · Current lesson 38.3.3
>
> **[Next → 39 Mastery Assessments and Capstones](../../39-mastery-assessments-and-capstones/README.md#mastery-assessments-and-capstones)**
>
> [← Previous · 38.3.2 Scientific ML](02-scientific-ml.md#scientific-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-3-3)

<!-- learning-navigation: end 38.3.3 top -->

**How does a symbolic constraint alter a learned score?** A learned model scores three candidate bins A, B and C by suitability. A handling rule restricts the allowed set. Choose the highest-scoring allowed bin. When rules exclude every bin, abstain and request human resolution. Keep rejected scores so the decision is auditable.

![allowed = ['A', 'B'] gives B.](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-3.png)

Follow the input into the calculation. An incorrect constraint can systematically reject correct predictions. Log the applied rule and evaluate both errors and abstentions.

From the course folder run `python 38-research-and-experimental-practice/03-advanced-electives/examples/38-3-3.py`. [Open the script](examples/38-3-3.py).

```python
allowed = ['A', 'B']
scores={'A':0.4,'B':0.9,'C':0.7}
print(max(allowed,key=scores.get) if allowed else 'abstain')
```

Expected output

```text
B
```

<a id="quiz-38-3-3"></a>

## Practical quiz

> [!TIP]
> Change `allowed` to `['C']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-3-3.md) · [Fresh retry](practice/38-3-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 38.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 9 of 9 in this chapter**
> 📍 Course step 557 of 579 · Current lesson 38.3.3
>
> **[Next → 39 Mastery Assessments and Capstones](../../39-mastery-assessments-and-capstones/README.md#mastery-assessments-and-capstones)**
>
> [← Previous · 38.3.2 Scientific ML](02-scientific-ml.md#scientific-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-3-3)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-3.png)

<!-- learning-navigation: end 38.3.3 bottom -->
