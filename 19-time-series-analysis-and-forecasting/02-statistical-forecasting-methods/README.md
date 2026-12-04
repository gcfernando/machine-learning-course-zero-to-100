<!-- node-id: 19.2; role: topic -->
# Statistical Forecasting Methods
<!-- learning-navigation: start 19.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 3 of 10 in this chapter**
> 📍 Course step 343 of 579 · Current lesson 19.2
>
> **[Next → 19.2.1 Build AR, MA, ARMA and Intermittent-Demand Baselines](01-build-ar-ma-arma-and-intermittent-demand-baselines.md#build-ar-ma-arma-and-intermittent-demand-baselines)**
>
> [← Previous · 19.1 Time Series Fundamentals](../01-time-series-fundamentals/README.md#time-series-fundamentals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-2)

<!-- learning-navigation: end 19.2 top -->

**Which past value makes a fair baseline?** For a cycle of length two, the next slot corresponds to the penultimate observation. A naive forecast repeats the most recent level while a seasonal naive forecast repeats the last value at that slot. Record both before adapting parameters.

![history = [2, 8, 3, 9] gives 9 3.](../../assets/figures/19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/figures/19-2.png)

Follow the input into the calculation. At forecast time both values are known. Compare errors on future origins of the same horizon.

From the course folder run `python 19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/examples/19-2.py`. [Open the script](examples/19-2.py).

```python
history = [2, 8, 3, 9]
print(history[-1],history[-2])
```

Expected output

```text
9 3
```

**ARIMAX.** An ARIMA model with exogenous inputs can include a planned promotion in a forecast. The promotion value must be available for the forecast horizon. A realized future competitor price would require its own forecast or a stated scenario.

<a id="quiz-19-2"></a>

## Practical quiz

> [!TIP]
> Change `history` to `[7, 2, 8, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-2.md) · [Fresh retry](practice/19-2.md). Move on when you can justify your output on a new case.

- [19.2.1 Build AR, MA, ARMA and Intermittent-Demand Baselines](01-build-ar-ma-arma-and-intermittent-demand-baselines.md)

[Chapter](../README.md) · [Home](../../README.md)

[Fit an ARIMA drift, seasonal regression, Kalman filter and VAR with changed-input checks](../forecast-origin-lab.md).
<!-- learning-navigation: start 19.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 3 of 10 in this chapter**
> 📍 Course step 343 of 579 · Current lesson 19.2
>
> **[Next → 19.2.1 Build AR, MA, ARMA and Intermittent-Demand Baselines](01-build-ar-ma-arma-and-intermittent-demand-baselines.md#build-ar-ma-arma-and-intermittent-demand-baselines)**
>
> [← Previous · 19.1 Time Series Fundamentals](../01-time-series-fundamentals/README.md#time-series-fundamentals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-2)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/figures/19-2.png)

<!-- learning-navigation: end 19.2 bottom -->
