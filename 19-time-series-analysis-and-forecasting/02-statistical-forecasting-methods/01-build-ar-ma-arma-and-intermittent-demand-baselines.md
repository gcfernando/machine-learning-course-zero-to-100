<!-- node-id: 19.2.1; role: section -->
# Build AR, MA, ARMA and Intermittent-Demand Baselines
<!-- learning-navigation: start 19.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 4 of 10 in this chapter**
> 📍 Course step 344 of 579 · Current lesson 19.2.1
>
> **[Next → 19.3 Machine Learning for Forecasting](../03-machine-learning-for-forecasting/README.md#machine-learning-for-forecasting)**
>
> [← Previous · 19.2 Statistical Forecasting Methods](README.md#statistical-forecasting-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-2-1)

<!-- learning-navigation: end 19.2.1 top -->

**What changes an ARMA forecast?** A zero-intercept ARMA(1,1) with fixed coefficients predicts half the last observation plus a quarter of the last fitted innovation. An innovation is the difference between an observation and its earlier forecast. A moving-average error term operates on past surprises; it differs from averaging the last few levels. ARIMA applies this structure to a differenced series.

![last_and_error = [8, 4] gives 5.0.](../../assets/figures/19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/figures/19-2-1.png)

Follow the input into the calculation. An intermittent series has many zero intervals. Track both event spacing and size, and compare total demand over the replenishment window.

From the course folder run `python 19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/examples/19-2-1.py`. [Open the script](examples/19-2-1.py).

```python
last_and_error = [8, 4]
level,error=last_and_error
print(.5*level+.25*error)
```

Expected output

```text
5.0
```

<a id="quiz-19-2-1"></a>

## Practical quiz

> [!TIP]
> Change `last_and_error` to `[8, -4]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-2-1.md) · [Fresh retry](practice/19-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 19.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 4 of 10 in this chapter**
> 📍 Course step 344 of 579 · Current lesson 19.2.1
>
> **[Next → 19.3 Machine Learning for Forecasting](../03-machine-learning-for-forecasting/README.md#machine-learning-for-forecasting)**
>
> [← Previous · 19.2 Statistical Forecasting Methods](README.md#statistical-forecasting-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-2-1)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/figures/19-2-1.png)

<!-- learning-navigation: end 19.2.1 bottom -->
