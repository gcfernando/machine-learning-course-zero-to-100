<!-- node-id: 19.3.1; role: section -->
# Backtest With a Fixed Forecast Origin

**By the end of this unit, you can replay a forecast using only observations and labels released by its origin.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [19 Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) → [19.3 Machine Learning for Forecasting](README.md#machine-learning-for-forecasting) → 19.3.1 Backtest With a Fixed Forecast Origin

**Build on the parent lesson.** [19.3 · Machine Learning for Forecasting](README.md#machine-learning-for-forecasting) introduces how to construct a forecast feature as it would have existed at the forecast origin.

**Before you start.** A forecast origin is the time when a prediction is made. Its horizon is how far ahead the answer lies. [Revisit 9.3.2 · Structure-Aware Methods](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure).

<!-- unit-reading-map -->

**In this unit**

[1. Backtest With a Fixed Forecast Origin](#lesson-19-3-1-part-1) · [2. Work it out · Replay a forecast using only observations and labels released by its origin](#lesson-19-3-1-part-2) · [3. Model and app · What information is allowed at a fixed forecast origin?](#lesson-19-3-1-part-3) · [Practice and answers](#lesson-19-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 19.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 6 of 10 in this chapter**
> 📍 Course step 346 of 579 · Current lesson 19.3.1
>
> **[Next → 19.4 Deep Learning for Time Series](../04-deep-learning-for-time-series/README.md#deep-learning-for-time-series)**
>
> [← Previous · 19.3 Machine Learning for Forecasting](README.md#machine-learning-for-forecasting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-3-1)

<!-- learning-navigation: end 19.3.1 top -->

</details>

<a id="lesson-19-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 19.3.1 / Steps 1–3 · Backtest With a Fixed Forecast Origin</strong></p>

<a id="lesson-19-3-1-step-1"></a>

## 1. Introduction: build intuition

A call occurred Tuesday but its label arrived Friday. Where does the forecast stop seeing observations?

At every forecast origin refit only on available earlier information.

<a id="lesson-19-3-1-step-2"></a>

## 2. What it is and why it matters

Freeze the origin after a known level of ten. A recursive rule adds two each step and feeds its own predictions back in. Three steps out gives sixteen without opening later sales. Direct models fit separate horizons, while multi-output models return a vector at once. A late covariate cannot enter any horizon unless it was known at this origin.

**In the shared project.** A time series is a sequence of measurements indexed by time. A forecast origin is the moment the prediction is issued. Its horizon is how far ahead the answer lies.

<a id="lesson-19-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use time order to test a forecast. A later report may be useful for evaluation while still being unavailable at the original forecast time.

Replay forecasts at explicit historical origins with the data and released labels available then.

<a id="lesson-19-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 19.3.1 / Steps 4–5 · Work it out · Replay a forecast using only observations and labels released by its origin</strong></p>

<a id="lesson-19-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![horizon = 3 gives 16.](../../assets/figures/19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/figures/19-3-1.png)

Follow the input into the calculation. Recursive forecast errors can propagate. Check every horizon separately against an origin-matched baseline.

<a id="lesson-19-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A call occurred Tuesday but its label arrived Friday. Use this case to replay a forecast using only observations and labels released by its origin.

**Worked reasoning.** A Thursday backtest must treat that label as unavailable, even though it appears in the finished CSV.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 19.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>horizon</code> | <code>3</code> |
| Line 2 · <code>level</code> | <code>10</code> |
| Terminal · final line | <code>16</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/examples/19-3-1.py`. [Open the script](examples/19-3-1.py).

```python
horizon = 3
level=10
for _ in range(horizon):
    level+=2
print(level)
```

Expected output

```text
16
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

<a id="lesson-19-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 19.3.1 / Steps 6–7 · Model and app · What information is allowed at a fixed forecast origin?</strong></p>

<a id="lesson-19-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

At every forecast origin refit only on available earlier information. Reusing the final training table for earlier dates can move answers back in time.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-19-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Reusing the final training table for earlier dates can move answers back in time.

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

<a id="quiz-19-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `horizon` to `1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-3-1.md) · [Fresh retry](practice/19-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-19-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** At every forecast origin refit only on available earlier information. Reusing the final training table for earlier dates can move answers back in time.

**Check your understanding.** What information is allowed at a fixed forecast origin?

**Try it.** At a January 8 origin, the earliest label release is January 11. How many released outcomes can a backtest use on January 8?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-19-3-1)

**You’re ready to continue when you can replay a forecast using only observations and labels released by its origin** on the closing exercise and explain how you checked your answer.

**Next unit.** [19.4 · Deep Learning for Time Series](../04-deep-learning-for-time-series/README.md#deep-learning-for-time-series). There you will create neural forecasting windows without sharing future observations across the split.

<!-- learning-navigation: start 19.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 6 of 10 in this chapter**
> 📍 Course step 346 of 579 · Current lesson 19.3.1
>
> **[Next → 19.4 Deep Learning for Time Series](../04-deep-learning-for-time-series/README.md#deep-learning-for-time-series)**
>
> [← Previous · 19.3 Machine Learning for Forecasting](README.md#machine-learning-for-forecasting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-3-1)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/figures/19-3-1.png)

<!-- learning-navigation: end 19.3.1 bottom -->
