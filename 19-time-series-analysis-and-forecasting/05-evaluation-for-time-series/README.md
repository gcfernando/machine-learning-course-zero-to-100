<!-- node-id: 19.5; role: topic -->
# Evaluation for Time Series
<!-- learning-navigation: start 19.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 8 of 10 in this chapter**
> 📍 Course step 348 of 579 · Current lesson 19.5
>
> **[Next → 19.6 Time Series Anomaly Detection and Other Tasks](../06-time-series-anomaly-detection-and-other-tasks/README.md#time-series-anomaly-detection-and-other-tasks)**
>
> [← Previous · 19.4 Deep Learning for Time Series](../04-deep-learning-for-time-series/README.md#deep-learning-for-time-series)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-5)

<!-- learning-navigation: end 19.5 top -->

**Does the average error hide the forecast horizon?** Fixed-origin forecasts for the next three days are 5,6,7. Compare with actuals at the matching horizons. Absolute errors for 5,8,8 are 0,2,1, giving mean one order. Evaluate multiple origins without shuffling. Percentage error is undefined at zero actual demand; MAE remains defined.

![actual = [5, 8, 8] gives 1.0.](../../assets/figures/19-time-series-analysis-and-forecasting/05-evaluation-for-time-series/figures/19-5.png)

Follow the input into the calculation. When scaling errors, compute the naive error denominator from training history alone.

From the course folder run `python 19-time-series-analysis-and-forecasting/05-evaluation-for-time-series/examples/19-5.py`. [Open the script](examples/19-5.py).

```python
actual = [5, 8, 8]
errors=[abs(f-y) for f,y in zip([5,6,7],actual)]
print(sum(errors)/3)
```

Expected output

```text
1.0
```

<a id="quiz-19-5"></a>

## Practical quiz

> [!TIP]
> Change `actual` to `[5, 6, 7]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-5.md) · [Fresh retry](practice/19-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 19.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 8 of 10 in this chapter**
> 📍 Course step 348 of 579 · Current lesson 19.5
>
> **[Next → 19.6 Time Series Anomaly Detection and Other Tasks](../06-time-series-anomaly-detection-and-other-tasks/README.md#time-series-anomaly-detection-and-other-tasks)**
>
> [← Previous · 19.4 Deep Learning for Time Series](../04-deep-learning-for-time-series/README.md#deep-learning-for-time-series)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-5)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/05-evaluation-for-time-series/figures/19-5.png)

<!-- learning-navigation: end 19.5 bottom -->
