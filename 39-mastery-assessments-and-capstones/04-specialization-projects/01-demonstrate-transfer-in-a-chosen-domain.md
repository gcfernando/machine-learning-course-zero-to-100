<!-- node-id: 39.4.1; role: section -->
# Demonstrate Transfer in a Chosen Domain
<!-- learning-navigation: start 39.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 10 of 10 in this chapter**
> 📍 Course step 567 of 579 · Current lesson 39.4.1
>
> **[Next → 40 Clean your first dataset](../../40-clean-your-first-dataset/README.md#clean-your-first-dataset)**
>
> [← Previous · 39.4 Specialization Projects](README.md#specialization-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-4-1)

<!-- learning-navigation: end 39.4.1 top -->

**Can a claimed improvement survive a new domain?** Compare a transferred rule against a site-specific baseline at each origin. Keep the paired errors for inspection. Positive differences indicate lower error under the transferred rule.

![errors = [2, 4, 3] gives [1, 1, 1].](../../assets/figures/39-mastery-assessments-and-capstones/04-specialization-projects/figures/39-4-1.png)

Follow the input into the calculation. Report failures as well as improvements. Few origins give weak evidence about generalization.

From the course folder run `python 39-mastery-assessments-and-capstones/04-specialization-projects/examples/39-4-1.py`. [Open the script](examples/39-4-1.py).

```python
errors = [2, 4, 3]
base=[3,5,4]
print([b-e for b,e in zip(base,errors)])
```

Expected output

```text
[1, 1, 1]
```

<a id="quiz-39-4-1"></a>

## Practical quiz

> [!TIP]
> Change `errors` to `[3, 5, 4]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-4-1.md) · [Fresh retry](practice/39-4-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 39.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 10 of 10 in this chapter**
> 📍 Course step 567 of 579 · Current lesson 39.4.1
>
> **[Next → 40 Clean your first dataset](../../40-clean-your-first-dataset/README.md#clean-your-first-dataset)**
>
> [← Previous · 39.4 Specialization Projects](README.md#specialization-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-4-1)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/04-specialization-projects/figures/39-4-1.png)

<!-- learning-navigation: end 39.4.1 bottom -->
