<!-- node-id: 38.2.1; role: section -->
# Run an Ablation and Write a Negative-Results Report
<!-- learning-navigation: start 38.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 5 of 9 in this chapter**
> 📍 Course step 553 of 579 · Current lesson 38.2.1
>
> **[Next → 38.3 Advanced Electives](../03-advanced-electives/README.md#advanced-electives)**
>
> [← Previous · 38.2 Execute and Report](README.md#execute-and-report)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-2-1)

<!-- learning-navigation: end 38.2.1 top -->

**Can an added feature hurt on held-out data?** A new sensor may duplicate a signal or encode random noise. Keep the same train/test rows, fit procedure and scoring rule while removing only that sensor. With error as the metric, a positive new-minus-old difference indicates harm. Test an alternative explanation using a deliberately irrelevant feature.

![new_error = 1.3 gives 0.3.](../../assets/figures/38-research-and-experimental-practice/02-execute-and-report/figures/38-2-1.png)

Follow the input into the calculation. Publish a failure at the frozen setting. Follow-up fixes address a new hypothesis and need a new evaluation plan.

From the course folder run `python 38-research-and-experimental-practice/02-execute-and-report/examples/38-2-1.py`. [Open the script](examples/38-2-1.py).

```python
new_error = 1.3
print(round(new_error-1.0,2))
```

Expected output

```text
0.3
```

<a id="quiz-38-2-1"></a>

## Practical quiz

> [!TIP]
> Change `new_error` to `1.0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-2-1.md) · [Fresh retry](practice/38-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 38.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 5 of 9 in this chapter**
> 📍 Course step 553 of 579 · Current lesson 38.2.1
>
> **[Next → 38.3 Advanced Electives](../03-advanced-electives/README.md#advanced-electives)**
>
> [← Previous · 38.2 Execute and Report](README.md#execute-and-report)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-2-1)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/02-execute-and-report/figures/38-2-1.png)

<!-- learning-navigation: end 38.2.1 bottom -->
