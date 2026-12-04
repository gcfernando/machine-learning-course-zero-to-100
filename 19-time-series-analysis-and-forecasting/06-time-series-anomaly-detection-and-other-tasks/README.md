<!-- node-id: 19.6; role: topic -->
# Time Series Anomaly Detection and Other Tasks
<!-- learning-navigation: start 19.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 9 of 10 in this chapter**
> 📍 Course step 349 of 579 · Current lesson 19.6
>
> **[Next → 19.7 Tools](../07-tools/README.md#tools)**
>
> [← Previous · 19.5 Evaluation for Time Series](../05-evaluation-for-time-series/README.md#evaluation-for-time-series)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-6)

<!-- learning-navigation: end 19.6 top -->

**Is a spike the same as a level change?** A frozen baseline is ten units. Examine only current and past residuals. The monitor flags a persistent rise after three consecutive readings exceed the baseline by more than two. One spike can deserve investigation even when this particular persistence rule remains quiet.

![recent = [13, 14, 15] gives True.](../../assets/figures/19-time-series-analysis-and-forecasting/06-time-series-anomaly-detection-and-other-tasks/figures/19-6.png)

Follow the input into the calculation. A flag identifies a pattern under a declared rule. Confirm the sensor, units and source process before changing a forecast.

From the course folder run `python 19-time-series-analysis-and-forecasting/06-time-series-anomaly-detection-and-other-tasks/examples/19-6.py`. [Open the script](examples/19-6.py).

```python
recent = [13, 14, 15]
print(all(x-10>2 for x in recent))
```

Expected output

```text
True
```

<a id="quiz-19-6"></a>

## Practical quiz

> [!TIP]
> Change `recent` to `[10, 14, 10]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-6.md) · [Fresh retry](practice/19-6.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 19.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 9 of 10 in this chapter**
> 📍 Course step 349 of 579 · Current lesson 19.6
>
> **[Next → 19.7 Tools](../07-tools/README.md#tools)**
>
> [← Previous · 19.5 Evaluation for Time Series](../05-evaluation-for-time-series/README.md#evaluation-for-time-series)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-6)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/06-time-series-anomaly-detection-and-other-tasks/figures/19-6.png)

<!-- learning-navigation: end 19.6 bottom -->
