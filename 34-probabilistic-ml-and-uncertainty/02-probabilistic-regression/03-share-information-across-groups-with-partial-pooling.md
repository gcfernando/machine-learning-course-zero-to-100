<!-- node-id: 34.2.3; role: section -->
# Share Information Across Groups With Partial Pooling
<!-- learning-navigation: start 34.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 7 of 13 in this chapter**
> 📍 Course step 523 of 579 · Current lesson 34.2.3
>
> **[Next → 34.3 Probabilistic Graphical Models](../03-probabilistic-graphical-models/README.md#probabilistic-graphical-models)**
>
> [← Previous · 34.2.2 Gaussian Process Regression](02-gaussian-process-regression.md#gaussian-process-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-2-3)

<!-- learning-navigation: end 34.2.3 top -->

**How far should a two-observation store move toward the group mean?** For a normal model with observation variance four, shared mean ten and group-mean prior variance one, four prior-equivalent observations pull the separate mean toward ten. An observed mean of sixteen with two measurements therefore gives (2×16 + 4×10)/6 = 12.

![count = 2 gives 12.0.](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-3.png)

Follow the input into the calculation. An unseen store uses the group prior. Compare seen and new groups separately in the accompanying lab.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/examples/34-2-3.py`. [Open the script](examples/34-2-3.py).

```python
count = 2
print(round((count*16+4*10)/(count+4),2))
```

Expected output

```text
12.0
```

<a id="quiz-34-2-3"></a>

## Practical quiz

> [!TIP]
> Change `count` to `20`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-2-3.md) · [Fresh retry](practice/34-2-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 34.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 7 of 13 in this chapter**
> 📍 Course step 523 of 579 · Current lesson 34.2.3
>
> **[Next → 34.3 Probabilistic Graphical Models](../03-probabilistic-graphical-models/README.md#probabilistic-graphical-models)**
>
> [← Previous · 34.2.2 Gaussian Process Regression](02-gaussian-process-regression.md#gaussian-process-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-2-3)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-3.png)

<!-- learning-navigation: end 34.2.3 bottom -->
