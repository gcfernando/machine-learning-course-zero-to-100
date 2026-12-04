<!-- node-id: 19; role: chapter -->
# Time Series Analysis and Forecasting

**By the end of this unit, you can choose a time axis that matches what a forecast is meant to predict.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 19.1 | Topic | [Time Series Fundamentals](01-time-series-fundamentals/README.md#time-series-fundamentals) |
| 19.2 | Topic | [Statistical Forecasting Methods](02-statistical-forecasting-methods/README.md#statistical-forecasting-methods) |
| 19.3 | Topic | [Machine Learning for Forecasting](03-machine-learning-for-forecasting/README.md#machine-learning-for-forecasting) |
| 19.4 | Topic | [Deep Learning for Time Series](04-deep-learning-for-time-series/README.md#deep-learning-for-time-series) |
| 19.5 | Topic | [Evaluation for Time Series](05-evaluation-for-time-series/README.md#evaluation-for-time-series) |
| 19.6 | Topic | [Time Series Anomaly Detection and Other Tasks](06-time-series-anomaly-detection-and-other-tasks/README.md#time-series-anomaly-detection-and-other-tasks) |
| 19.7 | Topic | [Tools](07-tools/README.md#tools) |

[Companion files, figures and worked solutions](../docs/companion-files/19.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A forecast origin is the time when a prediction is made. Its horizon is how far ahead the answer lies. [Revisit 9.3.2 · Structure-Aware Methods](../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure).

<!-- unit-reading-map -->

**In this unit**

[1. Time Series Analysis and Forecasting](#lesson-19-part-1) · [2. Work it out · Choose a time axis that matches what a forecast is meant to predict](#lesson-19-part-2) · [3. Model and app · What information could a forecaster actually have on January 8?](#lesson-19-part-3) · [Practice and answers](#lesson-19-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-19-part-1"></a>

<p class="lesson-band"><strong>Chapter 19 / Steps 1–3 · Time Series Analysis and Forecasting</strong></p>

<a id="lesson-19-step-1"></a>

## 1. Introduction: build intuition

It is January 8. Someone asks for next week's subscription forecast using everything the team actually knows today.

The event dates in the CSV appear out of order. How should a learner reconstruct what was knowable on January 8?

<a id="lesson-19-step-2"></a>

## 2. What it is and why it matters

A time series is a sequence of measurements indexed by time. A forecast origin is the moment the prediction is issued. Its horizon is how far ahead the answer lies.

**Chapter guide and learning sequence**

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

<a id="lesson-19-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use time order to test a forecast. A later report may be useful for evaluation while still being unavailable at the original forecast time.

Define the event being forecast, forecast origin and horizon before building a time series.

Before forecasting subscriptions for next week, ask which past outcomes have actually arrived.

Build training and evaluation inputs using the facts available at each prediction time. Keep delayed labels separate until their release dates before measuring errors.

<a id="lesson-19-part-2"></a>

<p class="lesson-band"><strong>Chapter 19 / Steps 4–5 · Work it out · Choose a time axis that matches what a forecast is meant to predict</strong></p>

<a id="lesson-19-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

<a id="lesson-19-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A subscription occurs Monday but is reported Thursday. Use this case to choose a time axis that matches what a forecast is meant to predict.

**Worked reasoning.** Counting Thursday as its occurrence would turn reporting delays into an apparent change in demand.

**Work it through on paper.** Start with opportunities that had occurred by then. Separately keep only outcomes released by that date. The earliest release in the shared table is January 11, so the count of available outcomes is zero.

**Manual calculation or check.** Choose January 8 as the simulated date when a forecast is issued. Even the earliest answer is released January 11, so zero outcomes are available. Five calls occurred on January 1; counts of opportunities and known outcomes are different series.

From the course folder run `python projects/pre-call/course_cases.py timeline`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timeline)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `known_outcomes_at_origin` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    cutoff_day = "2025-01-08"
    known = [r for r in train if r["label_available_at_utc"][:10] <= cutoff_day]
    print(len(known), min(r["label_available_at_utc"][:10] for r in train))

<a id="lesson-19-part-3"></a>

<p class="lesson-band"><strong>Chapter 19 / Steps 6–7 · Model and app · What information could a forecaster actually have on January 8?</strong></p>

<a id="lesson-19-step-6"></a>

## 6. Show how to apply the concept to a model

Build training and evaluation inputs using the facts available at each prediction time. Keep delayed labels separate until their release dates before measuring errors.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-19-step-7"></a>

## 7. Show the complete client-application-to-model flow

Before forecasting subscriptions for next week, ask which past outcomes have actually arrived.

Today's browser result is immediately available. Any report about its actual error must wait for the outcome window and reporting delay.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 1,
      "channel": "email"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.3300667101918393,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-19-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Before forecasting subscriptions for next week, ask which past outcomes have actually arrived.

**Check your understanding.** What information could a forecaster actually have on January 8?

**Try it.** Could you forecast daily subscriptions by counting labels on their release date and calling that the subscription date?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-19)

**You’re ready to continue when you can choose a time axis that matches what a forecast is meant to predict** on the closing exercise and explain how you checked your answer.

**Next unit.** [19.1 · Time Series Fundamentals](01-time-series-fundamentals/README.md#time-series-fundamentals). There you will distinguish a recorded zero from a missing day in a time series.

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
