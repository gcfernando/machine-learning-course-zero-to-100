<!-- node-id: 15.3; role: topic -->
# Metrics for Other Tasks
<!-- learning-navigation: start 15.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 11 of 22 in this chapter**
> 📍 Course step 286 of 579 · Current lesson 15.3
>
> **[Next → 15.3.1 Measure Mistakes on Ordered Ratings](01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings)**
>
> [← Previous · 15.2.1 Check Regression Metric Edge Cases](../02-regression-metrics/01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-3)

<!-- learning-navigation: end 15.3 top -->

**How many relevant items appear in a shortlist?** A search query has three known relevant documents A,C,D. For each three-item list, intersect retrieved IDs with relevant IDs and divide by three. Recall at three depends on a declared relevant set and on judging completeness.

![retrieved = 'ABC' gives 0.667.](../../assets/figures/15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/figures/15-3.png)

Follow the input into the calculation. This recall ignores order inside the top three; reciprocal rank and discounted gain value earlier hits.

From the course folder run `python 15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/examples/15-3.py`. [Open the script](examples/15-3.py).

```python
retrieved = 'ABC'
print(round(len(set(retrieved)&set('ACD'))/3,3))
```

Expected output

```text
0.667
```

<a id="quiz-15-3"></a>

## Practical quiz

> [!TIP]
> Change `retrieved` to `'ACD'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-3.md) · [Fresh retry](practice/15-3.md). Move on when you can justify your output on a new case.

- [15.3.1 Measure Mistakes on Ordered Ratings](01-measure-mistakes-on-ordered-ratings.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 15.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 11 of 22 in this chapter**
> 📍 Course step 286 of 579 · Current lesson 15.3
>
> **[Next → 15.3.1 Measure Mistakes on Ordered Ratings](01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings)**
>
> [← Previous · 15.2.1 Check Regression Metric Edge Cases](../02-regression-metrics/01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-3)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/figures/15-3.png)

<!-- learning-navigation: end 15.3 bottom -->
