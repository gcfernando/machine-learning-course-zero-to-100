<!-- node-id: 19.5; role: topic -->
# Evaluation for Time Series

**By the end of this unit, you can compare forecast errors at a common horizon and set of origins.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [19 Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) → 19.5 Evaluation for Time Series

**Build on the parent lesson.** [19 · Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) introduces how to choose a time axis that matches what a forecast is meant to predict.

**Before you start.** A forecast origin is the time when a prediction is made. Its horizon is how far ahead the answer lies. [Revisit 9.3.2 · Structure-Aware Methods](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure).

<!-- unit-reading-map -->

**In this unit**

[1. Evaluation for Time Series](#lesson-19-5-part-1) · [2. Work it out · Compare forecast errors at a common horizon and set of origins](#lesson-19-5-part-2) · [3. Model and app · Why compare forecasts at equal horizons?](#lesson-19-5-part-3) · [Practice and answers](#lesson-19-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 19.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 8 of 10 in this chapter**
> 📍 Course step 348 of 579 · Current lesson 19.5
>
> **[Next → 19.6 Time Series Anomaly Detection and Other Tasks](../06-time-series-anomaly-detection-and-other-tasks/README.md#time-series-anomaly-detection-and-other-tasks)**
>
> [← Previous · 19.4 Deep Learning for Time Series](../04-deep-learning-for-time-series/README.md#deep-learning-for-time-series)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-5)

<!-- learning-navigation: end 19.5 top -->

</details>

<a id="lesson-19-5-part-1"></a>

<p class="lesson-band"><strong>Topic 19.5 / Steps 1–3 · Evaluation for Time Series</strong></p>

<a id="lesson-19-5-step-1"></a>

## 1. Introduction: build intuition

An error made one day ahead and one made a month ahead answer different questions. Does the average error hide the forecast horizon?

Compare forecasts at equal horizons.

<a id="lesson-19-5-step-2"></a>

## 2. What it is and why it matters

Fixed-origin forecasts for the next three days are 5,6,7. Compare with actuals at the matching horizons. Absolute errors for 5,8,8 are 0,2,1, giving mean one order. Evaluate multiple origins without shuffling. Percentage error is undefined at zero actual demand; MAE remains defined.

**In the shared project.** A time series is a sequence of measurements indexed by time. A forecast origin is the moment the prediction is issued. Its horizon is how far ahead the answer lies.

<a id="lesson-19-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use time order to test a forecast. A later report may be useful for evaluation while still being unavailable at the original forecast time.

Compare forecasts for the same origins, horizons and target units.

<a id="lesson-19-5-part-2"></a>

<p class="lesson-band"><strong>Topic 19.5 / Steps 4–5 · Work it out · Compare forecast errors at a common horizon and set of origins</strong></p>

<a id="lesson-19-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![actual = [5, 8, 8] gives 1.0.](../../assets/figures/19-time-series-analysis-and-forecasting/05-evaluation-for-time-series/figures/19-5.png)

Follow the input into the calculation. When scaling errors, compute the naive error denominator from training history alone.

<a id="lesson-19-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An error made one day ahead and one made a month ahead answer different questions. Use this case to compare forecast errors at a common horizon and set of origins.

**Worked reasoning.** Pair forecasts made at the same origin for the same future time.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 19.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>actual</code> | <code>[5, 8, 8]</code> |
| Line 2 · <code>errors</code> | <code>[0, 2, 1]</code> |
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 19-time-series-analysis-and-forecasting/05-evaluation-for-time-series/examples/19-5.py`. [Open the script](examples/19-5.py).

```python
actual = [5, 8, 8]
errors=[abs(f-y) for f,y in zip([5,6,7],actual)]
print(sum(errors)/3)
```

Expected output

```text
1.0
```

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-19-5-part-3"></a>

<p class="lesson-band"><strong>Topic 19.5 / Steps 6–7 · Model and app · Why compare forecasts at equal horizons?</strong></p>

<a id="lesson-19-5-step-6"></a>

## 6. Show how to apply the concept to a model

Compare forecasts at equal horizons. A short-horizon training result is a different question from performance on later customer groups.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-19-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

A short-horizon training result is a different question from performance on later customer groups.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-19-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `actual` to `[5, 6, 7]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-5.md) · [Fresh retry](practice/19-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-19-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare forecasts at equal horizons. A short-horizon training result is a different question from performance on later customer groups.

**Check your understanding.** Why compare forecasts at equal horizons?

**Try it.** Two forecasters make errors on different forecast horizons. What comparison would make their scores interpretable?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-19-5)

**You’re ready to continue when you can compare forecast errors at a common horizon and set of origins** on the closing exercise and explain how you checked your answer.

**Next unit.** [19.6 · Time Series Anomaly Detection and Other Tasks](../06-time-series-anomaly-detection-and-other-tasks/README.md#time-series-anomaly-detection-and-other-tasks). There you will investigate a spike in a time series using the event and reporting dates.

<!-- learning-navigation: start 19.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 8 of 10 in this chapter**
> 📍 Course step 348 of 579 · Current lesson 19.5
>
> **[Next → 19.6 Time Series Anomaly Detection and Other Tasks](../06-time-series-anomaly-detection-and-other-tasks/README.md#time-series-anomaly-detection-and-other-tasks)**
>
> [← Previous · 19.4 Deep Learning for Time Series](../04-deep-learning-for-time-series/README.md#deep-learning-for-time-series)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-5)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/05-evaluation-for-time-series/figures/19-5.png)

<!-- learning-navigation: end 19.5 bottom -->
