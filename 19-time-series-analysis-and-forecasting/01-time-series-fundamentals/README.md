<!-- node-id: 19.1; role: topic -->
# Time Series Fundamentals
<!-- learning-navigation: start 19.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 2 of 10 in this chapter**
> 📍 Course step 342 of 579 · Current lesson 19.1
>
> **[Next → 19.2 Statistical Forecasting Methods](../02-statistical-forecasting-methods/README.md#statistical-forecasting-methods)**
>
> [← Previous · 19 Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-1)

<!-- learning-navigation: end 19.1 top -->

**What repeats at the same time each week?** For a shop alternating weekday and weekend observations, compare like slots across cycles. A rise from 10 to 13 on matching weekday slots is a three-order change beyond the repeated day-type pattern. First align timestamps, units and frequency. Calendar shifts and missing hours can masquerade as trend.

![cycles = [10, 16, 13, 19] gives 3 3.](../../assets/figures/19-time-series-analysis-and-forecasting/01-time-series-fundamentals/figures/19-1.png)

Follow the input into the calculation. Differencing at the seasonal lag cancels a stable seasonal offset. Inspect the remaining series for changing mean or spread.

From the course folder run `python 19-time-series-analysis-and-forecasting/01-time-series-fundamentals/examples/19-1.py`. [Open the script](examples/19-1.py).

```python
cycles = [10, 16, 13, 19]
print(cycles[2]-cycles[0], cycles[3]-cycles[1])
```

Expected output

```text
3 3
```

**Trends.** Sales of 10, 12 and 14 across three weeks suggest an upward pattern. Three observations give weak evidence about its persistence. Compare an extrapolated trend with a last-value baseline on later origins.

<a id="quiz-19-1"></a>

## Practical quiz

> [!TIP]
> Change `cycles` to `[5, 11, 5, 11]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-1.md) · [Fresh retry](practice/19-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 19.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 2 of 10 in this chapter**
> 📍 Course step 342 of 579 · Current lesson 19.1
>
> **[Next → 19.2 Statistical Forecasting Methods](../02-statistical-forecasting-methods/README.md#statistical-forecasting-methods)**
>
> [← Previous · 19 Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-1)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/01-time-series-fundamentals/figures/19-1.png)

<!-- learning-navigation: end 19.1 bottom -->
