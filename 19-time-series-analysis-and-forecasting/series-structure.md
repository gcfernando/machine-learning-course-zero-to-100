# Separate trend, seasonal pattern and lag dependence

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** What remains predictable once you account for the alternating shifts? Use [the data in lesson 19](README.md#lesson-19-step-4) and [its worked reasoning](README.md#lesson-19-step-5) to make a prediction. After the lab, [trace the application response](README.md#lesson-19-step-7) and [try the lesson exercise](README.md#lesson-19-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Use the [NumPy example](series-structure.py) on the core CPU environment. Work with the history available at the forecast origin. Applying a decomposition fitted to the full evaluation period would leak future observations into the exercise.

```bash
python 19-time-series-analysis-and-forecasting/series-structure.py
```

## Decompose an alternating shift series

Orders in eight periods were 2, 6, 4, 8, 6, 10, 8 and 12. Fit an intercept, time starting at zero, and an alternating shift code of −1 or +1. The fitted baseline is 3.5, the slope is one order per period, and the seasonal adjustment is −1.5 or +1.5. Subtract the trend and seasonal contribution from each row to obtain a zero remainder in this synthetic case. The mean in the last four periods exceeds the first four by four orders. A deterministic trend changes the expected level across time, violating the constant-mean condition for weak stationarity. A short plot or sample mean alone cannot prove stationarity in a real population. [Time-series decomposition](https://otexts.com/fpp3/decomposition.html) · [Stationarity and differencing](https://otexts.com/fpp3/arima.html)

**Try it.** Subtract the matching shift two periods earlier. What is left? Every difference equals two. Adding five to all eight observed values raises only the fitted intercept. It leaves the slope, alternating effect and seasonal differences unchanged.

## Measure a direct lag after controlling for the nearer lag

Use observations 1, 3, 2, 4, 3, 6, 2, 5, 4 and 7. For the lag-two sample autocorrelation, center the whole series, multiply pairs two positions apart and divide their sum by the total squared centered values. This convention gives **0.4430**. For an OLS estimate of lag-two partial autocorrelation, regress the current values on an intercept, lag one and lag two over the eight aligned rows. The lag-two coefficient is **0.7778**. Naming the estimator matters for a short sample. Neither number establishes a causal effect. [PACF estimators](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.pacf.html)

**Try it.** Replace every observation by three times its value plus twenty. Predict both lag statistics before running the example. Both are unchanged here: centering removes the offset in the ACF and its scale cancels in the ratio. With a regression intercept, the same change of scale on response and both lag predictors preserves the OLS slopes.

## Update level, trend and seasonal effect

Simple exponential smoothing blends the new observation with the previous level. From 10 with smoothing weight 0.25, observations 14 and then 12 give levels **11** and **11.25**. A smaller weight changes the level more slowly.

For additive Holt–Winters take a previous level of 10, trend of 1, and an old seasonal effect of 2 for the returning shift. The prior forecast is **13**. A new observation of 15 arrives. With level and trend weights of 0.5 and seasonal weight of 0.25, the new level is halfway between 11 and 15−2, or **12**. The trend halfway between the previous slope and the observed level change is **1.5**. Update the seasonal effect from 2 toward the new observation minus the prior nonseasonal forecast (15−11). The new seasonal effect is **2.5**. Predicting the next shift would require its corresponding seasonal index. [Exponential smoothing and Holt–Winters](https://otexts.com/fpp3/exponential-smoothing.html)

**Fresh retry.** With the same prior state, substitute an observation of 11. The new state is level **10**, trend **0.5**, seasonal effect **1.5**. The prior forecast remains 13 in both trials because it was issued before observing the outcome. The executable asserts both states.

[Statistical forecasting methods](02-statistical-forecasting-methods/README.md) · [Jump to the forecast-origin lab](forecast-origin-lab.md)


## Connection to the shared call project

Choose the calendar and what you count before inspecting a series. Opportunity volume by call date differs from known subscriptions by label release date.

From the course folder, run `python projects/pre-call/course_cases.py timeline`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
