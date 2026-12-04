<!-- node-id: 19.3; role: topic -->
# Machine Learning for Forecasting
<!-- learning-navigation: start 19.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 5 of 10 in this chapter**
> 📍 Course step 345 of 579 · Current lesson 19.3
>
> **[Next → 19.3.1 Backtest With a Fixed Forecast Origin](01-backtest-with-a-fixed-forecast-origin.md#backtest-with-a-fixed-forecast-origin)**
>
> [← Previous · 19.2.1 Build AR, MA, ARMA and Intermittent-Demand Baselines](../02-statistical-forecasting-methods/01-build-ar-ma-arma-and-intermittent-demand-baselines.md#build-ar-ma-arma-and-intermittent-demand-baselines)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-3)

<!-- learning-navigation: end 19.3 top -->

**Can a rolling feature see tomorrow?** Train a predictor of the next day using a rolling average of the two most recent observed days. At the end of day three, with counts 5,7,9, that average is eight. A centered window would require a future count. Future covariates such as planned holidays are usable only if the schedule was already available at forecast time.

![history = [5, 7, 9] gives 8.0.](../../assets/figures/19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/figures/19-3.png)

Follow the input into the calculation. Shift lagged features before the target and compute them independently inside each backtest boundary.

From the course folder run `python 19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/examples/19-3.py`. [Open the script](examples/19-3.py).

```python
history = [5, 7, 9]
print(sum(history[-2:])/2)
```

Expected output

```text
8.0
```

<a id="quiz-19-3"></a>

## Practical quiz

> [!TIP]
> Change `history` to `[5, 7, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-3.md) · [Fresh retry](practice/19-3.md). Move on when you can justify your output on a new case.

- [19.3.1 Backtest With a Fixed Forecast Origin](01-backtest-with-a-fixed-forecast-origin.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 19.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 5 of 10 in this chapter**
> 📍 Course step 345 of 579 · Current lesson 19.3
>
> **[Next → 19.3.1 Backtest With a Fixed Forecast Origin](01-backtest-with-a-fixed-forecast-origin.md#backtest-with-a-fixed-forecast-origin)**
>
> [← Previous · 19.2.1 Build AR, MA, ARMA and Intermittent-Demand Baselines](../02-statistical-forecasting-methods/01-build-ar-ma-arma-and-intermittent-demand-baselines.md#build-ar-ma-arma-and-intermittent-demand-baselines)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-3)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/figures/19-3.png)

<!-- learning-navigation: end 19.3 bottom -->
