<!-- node-id: 15.4; role: topic -->
# Visualization for Model Evaluation
<!-- learning-navigation: start 15.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 13 of 22 in this chapter**
> 📍 Course step 288 of 579 · Current lesson 15.4
>
> **[Next → 15.5 Error Analysis](../05-error-analysis/README.md#error-analysis)**
>
> [← Previous · 15.3.1 Measure Mistakes on Ordered Ratings](../03-metrics-for-other-tasks/01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-4)

<!-- learning-navigation: end 15.4 top -->

**What belongs on a reliability diagram?** The horizontal axis shows a forecast probability. The vertical axis shows the observed event fraction among cases assigned to that bin. At forecast 0.7 with six late among ten, draw the point (0.7,0.6) below the diagonal. Include counts and uncertainty.

![late = 6 gives (0.7, 0.6).](../../assets/figures/15-model-evaluation-selection-and-comparison/04-visualization-for-model-evaluation/figures/15-4.png)

Follow the input into the calculation. Mark placement above the diagonal indicates more events than forecast at that score.

From the course folder run `python 15-model-evaluation-selection-and-comparison/04-visualization-for-model-evaluation/examples/15-4.py`. [Open the script](examples/15-4.py).

```python
late = 6
print((0.7,late/10))
```

Expected output

```text
(0.7, 0.6)
```

<a id="quiz-15-4"></a>

## Practical quiz

> [!TIP]
> Change `late` to `7`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-4.md) · [Fresh retry](practice/15-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 15.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 13 of 22 in this chapter**
> 📍 Course step 288 of 579 · Current lesson 15.4
>
> **[Next → 15.5 Error Analysis](../05-error-analysis/README.md#error-analysis)**
>
> [← Previous · 15.3.1 Measure Mistakes on Ordered Ratings](../03-metrics-for-other-tasks/01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-4)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/04-visualization-for-model-evaluation/figures/15-4.png)

<!-- learning-navigation: end 15.4 bottom -->
