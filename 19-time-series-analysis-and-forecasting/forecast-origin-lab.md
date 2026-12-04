# Forecast from the information available today

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Work the example and check the result</strong></p>

**Before you run the example.** Which observations and covariates could the forecaster actually know at the forecast origin? Use [the data in lesson 19.2](02-statistical-forecasting-methods/README.md#lesson-19-2-step-4) and [its worked reasoning](02-statistical-forecasting-methods/README.md#lesson-19-2-step-5) to make a prediction. After the lab, [trace the application response](02-statistical-forecasting-methods/README.md#lesson-19-2-step-7) and [try the lesson exercise](02-statistical-forecasting-methods/README.md#lesson-19-2-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Imagine forecasting tomorrow's orders for two counters in a shop. Mark the forecast origin, the last point when data reach the forecaster. Write down what you can know at that time. A promotion scheduled for tomorrow can be a predictor. Tomorrow's observed sales belong on the evaluation side.

Run the [complete NumPy program](forecast-origin-lab.py) from the course root. Each example includes a fresh case. Record the forecast before opening the answers below. The fixtures are small enough to audit by hand.

```bash
python 19-time-series-analysis-and-forecasting/forecast-origin-lab.py
```

## Estimate an ARIMA drift

In ARIMA(p,d,q), d counts ordinary differences. In the special case (0,1,0) with drift, successive changes fluctuate around a constant. Estimate that constant from observed changes. Starting at the last observation, add one drift per forecast step. For observations 10, 13, 12, 16 the changes are 3, −1 and 4. Their mean is 2. Two steps ahead the forecast is 16 + 2×2 = **20**. The forecast assumes that past drift persists. Use rolling origins to compare it with the no-drift forecast before adopting it. [Hyndman and Athanasopoulos, ARIMA models](https://otexts.com/fpp3/arima.html)

**Try it.** Today the history is 8, 11, 12. Predict three steps ahead. Tomorrow a value of 30 arrives. Does that change the forecast you would have issued today?

## Fit a seasonal regression with SARIMA errors

Start with two alternating shop shifts. Without promotions, their sales are 10 and 20. The seasonal period is two observations. A seasonal random walk forecasts the last matching shift's sales. This is the special SARIMA model with one seasonal difference and no AR or MA terms. With an external predictor x, apply that same model to sales after subtracting the promotion effect βx. The next forecast is the matching shift's sales plus β times the change in its promotion indicator. This is a simple SARIMAX specification. [Seasonal ARIMA](https://otexts.com/fpp3/arima.html#seasonal-arima-models) · [Dynamic regression](https://otexts.com/fpp3/dynamic-regression.html)

| Time | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Orders | 10 | 20 | 13 | 20 | 10 | 23 |
| Promotion units | 0 | 0 | 1 | 0 | 0 | 1 |

Subtract the value two periods earlier in each row. Changes in orders are [3,0,−3,3] and promotion changes are [1,0,−1,1]. The least-squares slope through zero is the sum of products divided by the sum of squared promotion changes, or 9/3 = **3 orders per unit**. At time 7 the matching shift at time 5 sold 10 with no promotion. With one planned unit the forecast is **13**.

**Try it.** Calculate the forecasts for zero and two planned units. Explain what you would report if the promotion were undecided. Why would an unchanged promotion schedule across every matching shift prevent you from estimating its effect this way?

## Predict with ARIMAX errors

A known promotion can also enter a regression with nonseasonal ARIMA errors. Fix the residual AR(1) coefficient at 0.5 for this exercise. Sales are [4, 5, 1, 3.5] and promotion units are [0, 1, 0, 1]. Subtract half the previous sales value from each later value. Do the same to the promotion series. The transformed rows obey a simple regression through zero with slope 3. The last sales residual is 3.5 minus 3, or 0.5. At the next forecast origin, carry half of this residual forward and add three times the planned promotion units. One unit gives **3.25**. The executable fits the slope using only the historical rows. This is regression with ARIMA errors in the terminology of the source. [Dynamic regression](https://otexts.com/fpp3/dynamic-regression.html)

**Try it.** If the plan changes to two units, the next forecast becomes 6 + 0.25 = **6.25**. With no promotion it becomes **0.25**. An unknown future promotion calls for separate scenarios. Checking a scenario against observed sales must wait for the outcome.

## Update a hidden level with a Kalman filter

The latent level is the underlying demand you cannot directly observe. In a scalar random-walk model, the predicted level stays at the previous mean while its variance grows by process variance Q. A reading has independent noise variance R. The gain is predicted variance divided by predicted variance plus R. Move the mean by that fraction of the reading's error. Multiply the predicted variance by one minus the gain. This model assumes linear dynamics and a known noise scale. [Labbe, Kalman filter and predict/update model](https://filterpy.readthedocs.io/en/latest/kalman/KalmanFilter.html)

Start with mean 10 and variance 2. Let Q = 1 and R = 1. Before seeing the next reading your predicted mean is **10** and variance is **3**. After observing 14, the gain is 3/4. The filtered mean becomes **13** and the variance becomes **0.75**. Scoring 13 as a forecast made before seeing 14 would leak the reading.

**Try it.** With the same prior and reading, increase R to 9. Find the new mean and variance. Then predict one more step with a missing reading.

## Fit a two-series vector autoregression

A VAR(1) predicts a vector from the preceding vector. Each series can depend on both previous series. The program uses adjacent training pairs to fit two least-squares equations with no intercept. The four time-ordered observations are (8,2), (4.5,1), (2.5,0.5) and (1.375,0.25). The recovered first equation uses half of counter A plus a quarter of counter B. The second uses half of counter B. From the last observed pair the predicted next pair is **(0.75, 0.125)**. Both values are computed from the same previous pair. These synthetic numbers illustrate identifiability and timing, not order-count realism. [Hyndman and Athanasopoulos, vector autoregressions](https://otexts.com/fpp3/advanced.html#vector-autoregressions)

**Try it.** Predict from (2,4) and then independently from (4,2). Explain why a training set in which B always equals twice A cannot identify the separate effect of each counter.

## Worked answers

| Exercise | Result and reason |
|---|---|
| ARIMA | Changes of 3 and 1 average 2. The three-step forecast is 12 + 3×2 = **18**. The later value can inform the next origin. Keep the forecast already issued for honest evaluation. |
| Seasonal regression | Zero units gives **10** and two give **16**. Issue conditional scenarios if the schedule is undecided. When every seasonal predictor change is zero, the slope denominator is zero. |
| Kalman | Gain 3/12 gives a filtered mean **11** and variance **2.25**. With no subsequent reading, predict mean **11** and variance **3.25**. A noisier sensor moves the estimate less. |
| VAR | Predictions are **(2,2)** and **(2.5,1)**. Proportional lag columns supply only one independent predictor direction. Many coefficient pairs fit the same observations. |

> [!TIP]
> You are ready to continue when you can identify the information at each origin, reproduce the four fresh cases, and distinguish a prior forecast from an estimate updated with the outcome. [Statistical forecasting methods](02-statistical-forecasting-methods/README.md) · [Time-series chapter](README.md)


## Connection to the shared call project

Use January 8 as a forecast origin on the call table. Even the earliest outcome is released on January 11. Identify the volumes already observed without treating unreleased outcomes as negatives.

From the course folder, run `python projects/pre-call/course_cases.py timeline`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
