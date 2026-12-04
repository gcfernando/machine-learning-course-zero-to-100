<!-- node-id: 19.6; role: topic -->
# Time Series Anomaly Detection and Other Tasks

**By the end of this unit, you can investigate a spike in a time series using the event and reporting dates.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [19 Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) → 19.6 Time Series Anomaly Detection and Other Tasks

**Build on the parent lesson.** [19 · Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) introduces how to choose a time axis that matches what a forecast is meant to predict.

**Before you start.** A forecast origin is the time when a prediction is made. Its horizon is how far ahead the answer lies. [Revisit 9.3.2 · Structure-Aware Methods](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure).

<!-- unit-reading-map -->

**In this unit**

[1. Time Series Anomaly Detection and Other Tasks](#lesson-19-6-part-1) · [2. Work it out · Investigate a spike in a time series using the event and reporting dates](#lesson-19-6-part-2) · [3. Model and app · What other explanation should you consider for an unusual daily subscription total?](#lesson-19-6-part-3) · [Practice and answers](#lesson-19-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 19.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 9 of 10 in this chapter**
> 📍 Course step 349 of 579 · Current lesson 19.6
>
> **[Next → 19.7 Tools](../07-tools/README.md#tools)**
>
> [← Previous · 19.5 Evaluation for Time Series](../05-evaluation-for-time-series/README.md#evaluation-for-time-series)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-6)

<!-- learning-navigation: end 19.6 top -->

</details>

<a id="lesson-19-6-part-1"></a>

<p class="lesson-band"><strong>Topic 19.6 / Steps 1–3 · Time Series Anomaly Detection and Other Tasks</strong></p>

<a id="lesson-19-6-step-1"></a>

## 1. Introduction: build intuition

Ten labels arrive together after an outage. Is a spike the same as a level change?

An unusual daily count can mean a change in contact volume.

<a id="lesson-19-6-step-2"></a>

## 2. What it is and why it matters

A frozen baseline is ten units. Examine only current and past residuals. The monitor flags a persistent rise after three consecutive readings exceed the baseline by more than two. One spike can deserve investigation even when this particular persistence rule remains quiet.

**In the shared project.** A time series is a sequence of measurements indexed by time. A forecast origin is the moment the prediction is issued. Its horizon is how far ahead the answer lies.

<a id="lesson-19-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use time order to test a forecast. A later report may be useful for evaluation while still being unavailable at the original forecast time.

Check source outages, seasonality and reporting delays before interpreting a time anomaly as changed demand.

<a id="lesson-19-6-part-2"></a>

<p class="lesson-band"><strong>Topic 19.6 / Steps 4–5 · Work it out · Investigate a spike in a time series using the event and reporting dates</strong></p>

<a id="lesson-19-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The channel groups each contain a subscription and a non-subscription in this slice. Group size matters when comparing fractions.

**Miniature example.**

![recent = [13, 14, 15] gives True.](../../assets/figures/19-time-series-analysis-and-forecasting/06-time-series-anomaly-detection-and-other-tasks/figures/19-6.png)

Follow the input into the calculation. A flag identifies a pattern under a declared rule. Confirm the sensor, units and source process before changing a forecast.

<a id="lesson-19-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Ten labels arrive together after an outage. Use this case to investigate a spike in a time series using the event and reporting dates.

**Worked reasoning.** Sort by their event dates. If the events were spread over a week, the release spike describes logging, not necessarily demand.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 19.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>recent</code> | <code>[13, 14, 15]</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 19-time-series-analysis-and-forecasting/06-time-series-anomaly-detection-and-other-tasks/examples/19-6.py`. [Open the script](examples/19-6.py).

```python
recent = [13, 14, 15]
print(all(x-10>2 for x in recent))
```

Expected output

```text
True
```

<details markdown="1"><summary>Shared project comparison · groups</summary>

**Hand check on the call records.** On the full training cohort divide 15 subscriptions by 48 email calls and 13 by 48 phone calls. The rates are 31.25% and about 27.08%. The difference is about 4.17 percentage points.

From the course folder run `python projects/pre-call/course_cases.py groups`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (groups)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for channel in ("email", "phone"):
        rows = [r for r in train if r["channel"] == channel]
        positives = sum(r["subscribed_within_7d"] for r in rows)
        print(channel, positives, len(rows), positives / len(rows))

</details>

<a id="lesson-19-6-part-3"></a>

<p class="lesson-band"><strong>Topic 19.6 / Steps 6–7 · Model and app · What other explanation should you consider for an unusual daily subscription total?</strong></p>

<a id="lesson-19-6-step-6"></a>

## 6. Show how to apply the concept to a model

An unusual daily count can mean a change in contact volume. Check operational causes before interpreting it as changing subscription behavior.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-19-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check operational causes before interpreting it as changing subscription behavior.

The backend predicts for one call. Group rates belong in an evaluation report with denominators; the client should not label the current customer's outcome as a group fact.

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

<a id="quiz-19-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `recent` to `[10, 14, 10]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-6.md) · [Fresh retry](practice/19-6.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-19-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An unusual daily count can mean a change in contact volume. Check operational causes before interpreting it as changing subscription behavior.

**Check your understanding.** What other explanation should you consider for an unusual daily subscription total?

**Try it.** A surge in label releases follows a logging outage. Is it necessarily a surge in subscriptions?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-19-6)

**You’re ready to continue when you can investigate a spike in a time series using the event and reporting dates** on the closing exercise and explain how you checked your answer.

**Next unit.** [19.7 · Tools](../07-tools/README.md#tools). There you will record the information needed to repeat a historical forecast.

<!-- learning-navigation: start 19.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 9 of 10 in this chapter**
> 📍 Course step 349 of 579 · Current lesson 19.6
>
> **[Next → 19.7 Tools](../07-tools/README.md#tools)**
>
> [← Previous · 19.5 Evaluation for Time Series](../05-evaluation-for-time-series/README.md#evaluation-for-time-series)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-6)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/06-time-series-anomaly-detection-and-other-tasks/figures/19-6.png)

<!-- learning-navigation: end 19.6 bottom -->
