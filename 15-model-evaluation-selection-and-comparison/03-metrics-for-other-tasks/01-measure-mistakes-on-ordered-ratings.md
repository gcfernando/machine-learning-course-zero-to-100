<!-- node-id: 15.3.1; role: section -->
# Measure Mistakes on Ordered Ratings
<!-- learning-navigation: start 15.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 12 of 22 in this chapter**
> 📍 Course step 287 of 579 · Current lesson 15.3.1
>
> **[Next → 15.4 Visualization for Model Evaluation](../04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation)**
>
> [← Previous · 15.3 Metrics for Other Tasks](README.md#metrics-for-other-tasks)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-3-1)

<!-- learning-navigation: end 15.3.1 top -->

**Are two wrong ratings equally serious?** The true rating is five twice. Predicting four misses by one ordered step; predicting one misses by four. Exact accuracy gives both zero credit. A project may instead charge two points for predicting four and twenty for predicting one when the true rating is five.

![pred = [4, 1] gives 2.5.](../../assets/figures/15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/figures/15-3-1.png)

Follow the input into the calculation. Mean step distance assumes adjacent steps are equally costly. A declared cost matrix can express different consequences.

From the course folder run `python 15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/examples/15-3-1.py`. [Open the script](examples/15-3-1.py).

```python
pred = [4, 1]
distance=[abs(5-p) for p in pred]
print(sum(distance)/len(distance))
```

Expected output

```text
2.5
```

<a id="quiz-15-3-1"></a>

## Practical quiz

> [!TIP]
> Change `pred` to `[5, 4]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-3-1.md) · [Fresh retry](practice/15-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 12 of 22 in this chapter**
> 📍 Course step 287 of 579 · Current lesson 15.3.1
>
> **[Next → 15.4 Visualization for Model Evaluation](../04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation)**
>
> [← Previous · 15.3 Metrics for Other Tasks](README.md#metrics-for-other-tasks)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-3-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/figures/15-3-1.png)

<!-- learning-navigation: end 15.3.1 bottom -->
