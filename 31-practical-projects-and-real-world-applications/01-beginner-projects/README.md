<!-- node-id: 31.1; role: topic -->
# Beginner Projects
<!-- learning-navigation: start 31.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 31 · 2 of 7 in this chapter**
> 📍 Course step 488 of 579 · Current lesson 31.1
>
> **[Next → 31.2 Intermediate Projects](../02-intermediate-projects/README.md#intermediate-projects)**
>
> [← Previous · 31 Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-31-1)

<!-- learning-navigation: end 31.1 top -->

**Can a beginner project beat a simple baseline?** Predict four packing times with a constant of three minutes. Report absolute errors before building a more complicated model. Keep the final cases aside until choices are frozen and save the exact data recipe.

![actual = [2, 3, 4, 3] gives 0.5.](../../assets/figures/31-practical-projects-and-real-world-applications/01-beginner-projects/figures/31-1.png)

Follow the input into the calculation. Report the unit and denominator. Attach actual predictions so another reader can reproduce the score.

From the course folder run `python 31-practical-projects-and-real-world-applications/01-beginner-projects/examples/31-1.py`. [Open the script](examples/31-1.py).

```python
actual = [2, 3, 4, 3]
print(sum(abs(v-3) for v in actual)/len(actual))
```

Expected output

```text
0.5
```

<a id="quiz-31-1"></a>

## Practical quiz

> [!TIP]
> Change `actual` to `[3, 3, 3, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/31-1.md) · [Fresh retry](practice/31-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 31.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 31 · 2 of 7 in this chapter**
> 📍 Course step 488 of 579 · Current lesson 31.1
>
> **[Next → 31.2 Intermediate Projects](../02-intermediate-projects/README.md#intermediate-projects)**
>
> [← Previous · 31 Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-31-1)
> 🔎 [Open full-size figure](../../assets/figures/31-practical-projects-and-real-world-applications/01-beginner-projects/figures/31-1.png)

<!-- learning-navigation: end 31.1 bottom -->
