<!-- node-id: 19; role: chapter -->
# Time Series Analysis and Forecasting
<!-- learning-navigation: start 19 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 1 of 10 in this chapter**
> 📍 Course step 341 of 579 · Current chapter overview 19
>
> **[Next → 19.1 Time Series Fundamentals](01-time-series-fundamentals/README.md#time-series-fundamentals)**
>
> [← Previous · 18.9 Represent a category without inventing order](../18-deep-learning/09-deep-learning-for-tabular-data-specialized/README.md#represent-a-category-without-inventing-order)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 19 top -->

> [!NOTE]
> Start after Chapter 09 on splits. Predict future orders from information that existed at a declared forecast origin. Work from seasonal baselines to recursive and distributional forecasts. All introductory examples use standard Python.

- [19.1 Time Series Fundamentals](01-time-series-fundamentals/README.md)
- [19.2 Statistical Forecasting Methods](02-statistical-forecasting-methods/README.md)
- [19.2.1 Build AR, MA, ARMA and Intermittent-Demand Baselines](02-statistical-forecasting-methods/01-build-ar-ma-arma-and-intermittent-demand-baselines.md)
- [19.3 Machine Learning for Forecasting](03-machine-learning-for-forecasting/README.md)
- [19.3.1 Backtest With a Fixed Forecast Origin](03-machine-learning-for-forecasting/01-backtest-with-a-fixed-forecast-origin.md)
- [19.4 Deep Learning for Time Series](04-deep-learning-for-time-series/README.md)
- [19.5 Evaluation for Time Series](05-evaluation-for-time-series/README.md)
- [19.6 Time Series Anomaly Detection and Other Tasks](06-time-series-anomaly-detection-and-other-tasks/README.md)
- [19.7 Tools](07-tools/README.md)

[Rolling-origin lab](backtest.py) compares naive, seasonal, recursive and intermittent forecasts on untouched future values. The named neural architectures, state-space libraries and foundation models remain depth extensions.

![Read each line from one to two steps ahead. The seasonal and naive lines meet at the two-step horizon on this fixture.](../assets/figures/19-time-series-analysis-and-forecasting/figures/forecast-horizons.png)

Read each line from one to two steps ahead. The seasonal and naive lines meet at the two-step horizon on this fixture. The plotted values come from [backtest.py](backtest.py).

## Sources and review

Hyndman and Athanasopoulos, Forecasting: Principles and Practice, third edition, accessed 2026-12-03. [Forecast evaluation](https://otexts.com/fpp3/toolbox.html) · [ARIMA](https://otexts.com/fpp3/arima.html)

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

[Separate trend, seasonal pattern and lag dependence](series-structure.md).
<!-- learning-navigation: start 19 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 1 of 10 in this chapter**
> 📍 Course step 341 of 579 · Current chapter overview 19
>
> **[Next → 19.1 Time Series Fundamentals](01-time-series-fundamentals/README.md#time-series-fundamentals)**
>
> [← Previous · 18.9 Represent a category without inventing order](../18-deep-learning/09-deep-learning-for-tabular-data-specialized/README.md#represent-a-category-without-inventing-order)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 19 bottom -->
