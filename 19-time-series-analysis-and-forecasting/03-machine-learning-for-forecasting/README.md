<!-- node-id: 19.3; role: topic -->
# Machine Learning for Forecasting

**By the end of this unit, you can construct a forecast feature as it would have existed at the forecast origin.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [19 Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) → 19.3 Machine Learning for Forecasting

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 19.3.1 | Section | [Backtest With a Fixed Forecast Origin](01-backtest-with-a-fixed-forecast-origin.md#backtest-with-a-fixed-forecast-origin) |

**Build on the parent lesson.** [19 · Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) introduces how to choose a time axis that matches what a forecast is meant to predict.

**Before you start.** A forecast origin is the time when a prediction is made. Its horizon is how far ahead the answer lies. [Revisit 9.3.2 · Structure-Aware Methods](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure).

<!-- unit-reading-map -->

**In this unit**

[1. Machine Learning for Forecasting](#lesson-19-3-part-1) · [2. Work it out · Construct a forecast feature as it would have existed at the forecast origin](#lesson-19-3-part-2) · [3. Model and app · How could a historical aggregate leak future outcomes into a lag?](#lesson-19-3-part-3) · [Practice and answers](#lesson-19-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-19-3-part-1"></a>

<p class="lesson-band"><strong>Topic 19.3 / Steps 1–3 · Machine Learning for Forecasting</strong></p>

<a id="lesson-19-3-step-1"></a>

## 1. Introduction: build intuition

Stand at Friday morning on the timeline and cover everything to the right. Can a rolling feature see tomorrow?

Create a lag feature as it would have existed at each prediction time.

<a id="lesson-19-3-step-2"></a>

## 2. What it is and why it matters

Train a predictor of the next day using a rolling average of the two most recent observed days. At the end of day three, with counts 5,7,9, that average is eight. A centered window would require a future count. Future covariates such as planned holidays are usable only if the schedule was already available at forecast time.

**In the shared project.** A time series is a sequence of measurements indexed by time. A forecast origin is the moment the prediction is issued. Its horizon is how far ahead the answer lies.

<a id="lesson-19-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use time order to test a forecast. A later report may be useful for evaluation while still being unavailable at the original forecast time.

Use lagged features only when the same histories would be known at the deployment origin.

<a id="lesson-19-3-part-2"></a>

<p class="lesson-band"><strong>Topic 19.3 / Steps 4–5 · Work it out · Construct a forecast feature as it would have existed at the forecast origin</strong></p>

<a id="lesson-19-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![history = [5, 7, 9] gives 8.0.](../../assets/figures/19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/figures/19-3.png)

Follow the input into the calculation. Shift lagged features before the target and compute them independently inside each backtest boundary.

<a id="lesson-19-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Stand at Friday morning on the timeline and cover everything to the right. Use this case to construct a forecast feature as it would have existed at the forecast origin.

**Worked reasoning.** A weekly total using Friday evening’s calls cannot be known at that origin.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 19.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>history</code> | <code>[5, 7, 9]</code> |
| Terminal · final line | <code>8.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/examples/19-3.py`. [Open the script](examples/19-3.py).

```python
history = [5, 7, 9]
print(sum(history[-2:])/2)
```

Expected output

```text
8.0
```

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-19-3-part-3"></a>

<p class="lesson-band"><strong>Topic 19.3 / Steps 6–7 · Model and app · How could a historical aggregate leak future outcomes into a lag?</strong></p>

<a id="lesson-19-3-step-6"></a>

## 6. Show how to apply the concept to a model

Create a lag feature as it would have existed at each prediction time. Computing a complete historical aggregate can include future answers.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-19-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Computing a complete historical aggregate can include future answers.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-19-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `history` to `[5, 7, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-3.md) · [Fresh retry](practice/19-3.md). Move on when you can justify your output on a new case.

- [19.3.1 Backtest With a Fixed Forecast Origin](01-backtest-with-a-fixed-forecast-origin.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-19-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Create a lag feature as it would have existed at each prediction time. Computing a complete historical aggregate can include future answers.

**Check your understanding.** How could a historical aggregate leak future outcomes into a lag?

**Try it.** For a forecast made on Friday morning, may a rolling weekly feature include Friday evening’s calls?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-19-3)

**You’re ready to continue when you can construct a forecast feature as it would have existed at the forecast origin** on the closing exercise and explain how you checked your answer.

**Next unit.** [19.3.1 · Backtest With a Fixed Forecast Origin](01-backtest-with-a-fixed-forecast-origin.md#backtest-with-a-fixed-forecast-origin). There you will replay a forecast using only observations and labels released by its origin.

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
