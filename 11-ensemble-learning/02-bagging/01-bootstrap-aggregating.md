<!-- node-id: 11.2.1; role: section -->
# Bootstrap Aggregating
<!-- learning-navigation: start 11.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 4 of 12 in this chapter**
> 📍 Course step 210 of 579 · Current lesson 11.2.1
>
> **[Next → 11.2.2 Random Forest](02-random-forest.md#random-forest)**
>
> [← Previous · 11.2 Bagging](README.md#bagging)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-2-1)

<!-- learning-navigation: end 11.2.1 top -->

**Which training records did a bootstrap draw omit?** Draw four IDs with replacement from A, B, C and D. Repeats are allowed. A fit using A,A,C,D has never seen B. Predict B with that fit to contribute an out-of-bag estimate; related observations still need a group-aware split.

![draw = 'AACD' gives ['B'].](../../assets/figures/11-ensemble-learning/02-bagging/figures/11-2-1.png)

Follow the input into the calculation. Each omitted ID is available for that fit's out-of-bag prediction.

From the course folder run `python 11-ensemble-learning/02-bagging/examples/11-2-1.py`. [Open the script](examples/11-2-1.py).

```python
draw = 'AACD'
print(sorted(set('ABCD')-set(draw)))
```

Expected output

```text
['B']
```

<a id="quiz-11-2-1"></a>

## Practical quiz

> [!TIP]
> Change `draw` to `'BBBB'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-2-1.md) · [Fresh retry](practice/11-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 11.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 4 of 12 in this chapter**
> 📍 Course step 210 of 579 · Current lesson 11.2.1
>
> **[Next → 11.2.2 Random Forest](02-random-forest.md#random-forest)**
>
> [← Previous · 11.2 Bagging](README.md#bagging)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-2-1)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/02-bagging/figures/11-2-1.png)

<!-- learning-navigation: end 11.2.1 bottom -->
