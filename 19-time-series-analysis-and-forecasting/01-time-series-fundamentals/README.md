<!-- node-id: 19.1; role: topic -->
# Time Series Fundamentals

**By the end of this unit, you can distinguish a recorded zero from a missing day in a time series.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [19 Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) → 19.1 Time Series Fundamentals

**Build on the parent lesson.** [19 · Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) introduces how to choose a time axis that matches what a forecast is meant to predict.

**Before you start.** A forecast origin is the time when a prediction is made. Its horizon is how far ahead the answer lies. [Revisit 9.3.2 · Structure-Aware Methods](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure).

<!-- unit-reading-map -->

**In this unit**

[1. Time Series Fundamentals](#lesson-19-1-part-1) · [2. Work it out · Distinguish a recorded zero from a missing day in a time series](#lesson-19-1-part-2) · [3. Model and app · Why might a series indexed by event date differ from one indexed by label release date?](#lesson-19-1-part-3) · [Practice and answers](#lesson-19-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 19.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 2 of 10 in this chapter**
> 📍 Course step 342 of 579 · Current lesson 19.1
>
> **[Next → 19.2 Statistical Forecasting Methods](../02-statistical-forecasting-methods/README.md#statistical-forecasting-methods)**
>
> [← Previous · 19 Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-1)

<!-- learning-navigation: end 19.1 top -->

</details>

<a id="lesson-19-1-part-1"></a>

<p class="lesson-band"><strong>Topic 19.1 / Steps 1–3 · Time Series Fundamentals</strong></p>

<a id="lesson-19-1-step-1"></a>

## 1. Introduction: build intuition

A complete daily log says zero calls on Tuesday. What repeats at the same time each week?

A call date and a label release date describe different series.

<a id="lesson-19-1-step-2"></a>

## 2. What it is and why it matters

For a shop alternating weekday and weekend observations, compare like slots across cycles. A rise from 10 to 13 on matching weekday slots is a three-order change beyond the repeated day-type pattern. First align timestamps, units and frequency. Calendar shifts and missing hours can masquerade as trend.

**In the shared project.** A time series is a sequence of measurements indexed by time. A forecast origin is the moment the prediction is issued. Its horizon is how far ahead the answer lies.

<a id="lesson-19-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use time order to test a forecast. A later report may be useful for evaluation while still being unavailable at the original forecast time.

Distinguish observed zero counts from time intervals with no observation.

<a id="lesson-19-1-part-2"></a>

<p class="lesson-band"><strong>Topic 19.1 / Steps 4–5 · Work it out · Distinguish a recorded zero from a missing day in a time series</strong></p>

<a id="lesson-19-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

**Miniature example.**

![cycles = [10, 16, 13, 19] gives 3 3.](../../assets/figures/19-time-series-analysis-and-forecasting/01-time-series-fundamentals/figures/19-1.png)

Follow the input into the calculation. Differencing at the seasonal lag cancels a stable seasonal offset. Inspect the remaining series for changing mean or spread.

<a id="lesson-19-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A complete daily log says zero calls on Tuesday. Use this case to distinguish a recorded zero from a missing day in a time series.

**Worked reasoning.** Wednesday’s file is missing. Plot the first as zero and flag the second as unknown until its coverage is established.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 19.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>cycles</code> | <code>[10, 16, 13, 19]</code> |
| Terminal · final line | <code>3 3</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 19-time-series-analysis-and-forecasting/01-time-series-fundamentals/examples/19-1.py`. [Open the script](examples/19-1.py).

```python
cycles = [10, 16, 13, 19]
print(cycles[2]-cycles[0], cycles[3]-cycles[1])
```

Expected output

```text
3 3
```

**Trends.** Sales of 10, 12 and 14 across three weeks suggest an upward pattern. Three observations give weak evidence about its persistence. Compare an extrapolated trend with a last-value baseline on later origins.

<details markdown="1"><summary>Shared project comparison · timeline</summary>

**Hand check on the call records.** Choose January 8 as the simulated date when a forecast is issued. Even the earliest answer is released January 11, so zero outcomes are available. Five calls occurred on January 1; counts of opportunities and known outcomes are different series.

From the course folder run `python projects/pre-call/course_cases.py timeline`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timeline)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `known_outcomes_at_origin` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    cutoff_day = "2025-01-08"
    known = [r for r in train if r["label_available_at_utc"][:10] <= cutoff_day]
    print(len(known), min(r["label_available_at_utc"][:10] for r in train))

</details>

<a id="lesson-19-1-part-3"></a>

<p class="lesson-band"><strong>Topic 19.1 / Steps 6–7 · Model and app · Why might a series indexed by event date differ from one indexed by label release date?</strong></p>

<a id="lesson-19-1-step-6"></a>

## 6. Show how to apply the concept to a model

A call date and a label release date describe different series. Order each by the clock appropriate to the question.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-19-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Order each by the clock appropriate to the question.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-19-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `cycles` to `[5, 11, 5, 11]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-1.md) · [Fresh retry](practice/19-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-19-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A call date and a label release date describe different series. Order each by the clock appropriate to the question.

**Check your understanding.** Why might a series indexed by event date differ from one indexed by label release date?

**Try it.** A day has zero recorded opportunities and the next day is absent from an extract. Why distinguish them in a time series?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-19-1)

**You’re ready to continue when you can distinguish a recorded zero from a missing day in a time series** on the closing exercise and explain how you checked your answer.

**Next unit.** [19.2 · Statistical Forecasting Methods](../02-statistical-forecasting-methods/README.md#statistical-forecasting-methods). There you will compare a last-observation forecast with a moving average.

<!-- learning-navigation: start 19.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 2 of 10 in this chapter**
> 📍 Course step 342 of 579 · Current lesson 19.1
>
> **[Next → 19.2 Statistical Forecasting Methods](../02-statistical-forecasting-methods/README.md#statistical-forecasting-methods)**
>
> [← Previous · 19 Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-1)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/01-time-series-fundamentals/figures/19-1.png)

<!-- learning-navigation: end 19.1 bottom -->
