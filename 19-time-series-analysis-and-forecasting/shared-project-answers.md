# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-19"></a>

## 19 · Time Series Analysis and Forecasting

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What information could a forecaster actually have on January 8? | Before forecasting subscriptions for next week, ask which past outcomes have actually arrived. |
| Practice | Could you forecast daily subscriptions by counting labels on their release date and calling that the subscription date? | That would forecast releases. Define event time, observation window and reporting delay for the intended series before constructing it. |

**Project check.** The output includes `known_outcomes_at_origin` = `0`.

[Return to the lesson](README.md#time-series-analysis-and-forecasting)

<a id="answer-19-1"></a>

## 19.1 · Time Series Fundamentals

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why might a series indexed by event date differ from one indexed by label release date? | A call date and a label release date describe different series. Order each by the clock appropriate to the question. |
| Practice | A day has zero recorded opportunities and the next day is absent from an extract. Why distinguish them in a time series? | Zero is an observed count. The absent day may be missing data. Filling it with zero can introduce a false pattern. |

**Project check.** The output includes `known_outcomes_at_origin` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-time-series-fundamentals/solutions/19-1.md).

[Return to the lesson](01-time-series-fundamentals/README.md#time-series-fundamentals)

<a id="answer-19-2"></a>

## 19.2 · Statistical Forecasting Methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does one lag mean in a daily count series? | On a daily series one lag is the measurement for the preceding calendar day. Establish a regular date index before taking the previous row as yesterday’s value. |
| Practice | For illustrative daily call counts 8, 10 and 12, what do a last-value forecast and a three-day moving average predict next? | The last-value forecast is 12. The moving average is (8+10+12)/3 = 10. Evaluate both at the same future origins. |

**Interpretation.** Count calls per calendar day before constructing lagged values. A lag describes earlier measurements using units of time.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-statistical-forecasting-methods/solutions/19-2.md).

[Return to the lesson](02-statistical-forecasting-methods/README.md#statistical-forecasting-methods)

<a id="answer-19-2-1"></a>

## 19.2.1 · Build AR, MA, ARMA and Intermittent-Demand Baselines

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why can a volume forecast use earlier call counts when confirmed subscriptions are unavailable? | A forecast from January 8 may use prior call volume. It cannot use delayed subscription labels that first arrive on January 11. |
| Practice | Which uses a lagged observed count directly: an autoregressive term or a moving-average error term? | The autoregressive term uses earlier observations. A moving-average error term uses past forecast innovations. Preserve the time ordering for either. |

**Project check.** The output includes `known_outcomes_at_origin` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-statistical-forecasting-methods/solutions/19-2-1.md).

[Return to the lesson](02-statistical-forecasting-methods/01-build-ar-ma-arma-and-intermittent-demand-baselines.md#build-ar-ma-arma-and-intermittent-demand-baselines)

<a id="answer-19-3"></a>

## 19.3 · Machine Learning for Forecasting

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How could a historical aggregate leak future outcomes into a lag? | Create a lag feature as it would have existed at each prediction time. Computing a complete historical aggregate can include future answers. |
| Practice | For a forecast made on Friday morning, may a rolling weekly feature include Friday evening’s calls? | No. Compute every lag and window using data available at the morning forecast origin. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-machine-learning-for-forecasting/solutions/19-3.md).

[Return to the lesson](03-machine-learning-for-forecasting/README.md#machine-learning-for-forecasting)

<a id="answer-19-3-1"></a>

## 19.3.1 · Backtest With a Fixed Forecast Origin

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What information is allowed at a fixed forecast origin? | At every forecast origin refit only on available earlier information. Reusing the final training table for earlier dates can move answers back in time. |
| Practice | At a January 8 origin, the earliest label release is January 11. How many released outcomes can a backtest use on January 8? | Zero. Earlier opportunities can be counted as events, but their labels are still pending at the origin. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-machine-learning-for-forecasting/solutions/19-3-1.md).

[Return to the lesson](03-machine-learning-for-forecasting/01-backtest-with-a-fixed-forecast-origin.md#backtest-with-a-fixed-forecast-origin)

<a id="answer-19-4"></a>

## 19.4 · Deep Learning for Time Series

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What limits a deep sequence model fitted separately to these customers? | A sequence network needs ordered, sufficiently long histories. Two calls per customer give little basis for an elaborate customer sequence. |
| Practice | Why split by time before creating overlapping sequence windows for a neural forecaster? | Otherwise nearly identical windows or their future targets can cross evaluation boundaries. Track the cutoff, history and target interval for every window. |

**Project check.** The output includes `known_outcomes_at_origin` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-deep-learning-for-time-series/solutions/19-4.md).

[Return to the lesson](04-deep-learning-for-time-series/README.md#deep-learning-for-time-series)

<a id="answer-19-5"></a>

## 19.5 · Evaluation for Time Series

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why compare forecasts at equal horizons? | Compare forecasts at equal horizons. A short-horizon training result is a different question from performance on later customer groups. |
| Practice | Two forecasters make errors on different forecast horizons. What comparison would make their scores interpretable? | Score common origins and the same horizon, with the same units and observed outcomes. Report horizon-specific errors if several horizons matter. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-evaluation-for-time-series/solutions/19-5.md).

[Return to the lesson](05-evaluation-for-time-series/README.md#evaluation-for-time-series)

<a id="answer-19-6"></a>

## 19.6 · Time Series Anomaly Detection and Other Tasks

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What other explanation should you consider for an unusual daily subscription total? | An unusual daily count can mean a change in contact volume. Check operational causes before interpreting it as changing subscription behavior. |
| Practice | A surge in label releases follows a logging outage. Is it necessarily a surge in subscriptions? | No. Check event times, release delay and backfill. An anomaly in the reporting process can create a spike without a change in customer behavior. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-time-series-anomaly-detection-and-other-tasks/solutions/19-6.md).

[Return to the lesson](06-time-series-anomaly-detection-and-other-tasks/README.md#time-series-anomaly-detection-and-other-tasks)

<a id="answer-19-7"></a>

## 19.7 · Tools

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which date conventions must a forecasting tool preserve? | Check that the selected time-series tool preserves UTC timestamps, missing dates and the origin of each forecast. |
| Practice | What should a forecasting tool’s output record so another learner can rerun a historical forecast? | Record the forecast origin, horizon, input data version, lag rules, model settings and predictions. Later corrections can otherwise change the replay. |

**Project check.** The output includes `known_outcomes_at_origin` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-tools/solutions/19-7.md).

[Return to the lesson](07-tools/README.md#tools)
