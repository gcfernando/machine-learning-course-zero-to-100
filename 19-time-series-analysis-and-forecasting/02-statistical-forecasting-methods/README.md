<!-- node-id: 19.2; role: topic -->
# Statistical Forecasting Methods

**By the end of this unit, you can compare a last-observation forecast with a moving average.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [19 Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) → 19.2 Statistical Forecasting Methods

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 19.2.1 | Section | [Build AR, MA, ARMA and Intermittent-Demand Baselines](01-build-ar-ma-arma-and-intermittent-demand-baselines.md#build-ar-ma-arma-and-intermittent-demand-baselines) |

**Build on the parent lesson.** [19 · Time Series Analysis and Forecasting](../README.md#time-series-analysis-and-forecasting) introduces how to choose a time axis that matches what a forecast is meant to predict.

**Before you start.** A forecast origin is the time when a prediction is made. Its horizon is how far ahead the answer lies. [Revisit 9.3.2 · Structure-Aware Methods](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure).

<!-- unit-reading-map -->

**In this unit**

[1. Statistical Forecasting Methods](#lesson-19-2-part-1) · [2. Work it out · Compare a last-observation forecast with a moving average](#lesson-19-2-part-2) · [3. Model and app · What does one lag mean in a daily count series?](#lesson-19-2-part-3) · [Practice and answers](#lesson-19-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 19.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 3 of 10 in this chapter**
> 📍 Course step 343 of 579 · Current lesson 19.2
>
> **[Next → 19.2.1 Build AR, MA, ARMA and Intermittent-Demand Baselines](01-build-ar-ma-arma-and-intermittent-demand-baselines.md#build-ar-ma-arma-and-intermittent-demand-baselines)**
>
> [← Previous · 19.1 Time Series Fundamentals](../01-time-series-fundamentals/README.md#time-series-fundamentals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-2)

<!-- learning-navigation: end 19.2 top -->

</details>

<a id="lesson-19-2-part-1"></a>

<p class="lesson-band"><strong>Topic 19.2 / Steps 1–3 · Statistical Forecasting Methods</strong></p>

<a id="lesson-19-2-step-1"></a>

## 1. Introduction: build intuition

For illustrative daily counts 2, 4 and 6, the latest count predicts six. Which past value makes a fair baseline?

Count calls per calendar day before constructing lagged values.

<a id="lesson-19-2-step-2"></a>

## 2. What it is and why it matters

For a cycle of length two, the next slot corresponds to the penultimate observation. A naive forecast repeats the most recent level while a seasonal naive forecast repeats the last value at that slot. Record both before adapting parameters.

**In the shared project.** A time series is a sequence of measurements indexed by time. A forecast origin is the moment the prediction is issued. Its horizon is how far ahead the answer lies.

<a id="lesson-19-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use time order to test a forecast. A later report may be useful for evaluation while still being unavailable at the original forecast time.

Compare time-series models against simple level, last-value and seasonal baselines where appropriate.

<a id="lesson-19-2-part-2"></a>

<p class="lesson-band"><strong>Topic 19.2 / Steps 4–5 · Work it out · Compare a last-observation forecast with a moving average</strong></p>

<a id="lesson-19-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Two subscriptions appear among four opportunities, and the same customer contributes two rows.

**Miniature example.**

![history = [2, 8, 3, 9] gives 9 3.](../../assets/figures/19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/figures/19-2.png)

Follow the input into the calculation. At forecast time both values are known. Compare errors on future origins of the same horizon.

<a id="lesson-19-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For illustrative daily counts 2, 4 and 6, the latest count predicts six. Use this case to compare a last-observation forecast with a moving average.

**Worked reasoning.** Averaging the three predicts four. Write down which rule produced each number.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 19.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>history</code> | <code>[2, 8, 3, 9]</code> |
| Terminal · final line | <code>9 3</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/examples/19-2.py`. [Open the script](examples/19-2.py).

```python
history = [2, 8, 3, 9]
print(history[-1],history[-2])
```

Expected output

```text
9 3
```

**ARIMAX.** An ARIMA model with exogenous inputs can include a planned promotion in a forecast. The promotion value must be available for the forecast horizon. A realized future competitor price would require its own forecast or a stated scenario.

<details markdown="1"><summary>Shared project comparison · frequency</summary>

**Hand check on the call records.** Add the outcome flags: 1 + 0 + 0 + 1 = 2. Divide by four calls to get 0.5. Extending the same count to all training calls gives 28/96, about 0.292.

From the course folder run `python projects/pre-call/course_cases.py frequency`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (frequency)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `share` = `0.5`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [row["subscribed_within_7d"] for row in train[:4]]
    print(sum(flags), len(flags), sum(flags) / len(flags))

</details>

<a id="lesson-19-2-part-3"></a>

<p class="lesson-band"><strong>Topic 19.2 / Steps 6–7 · Model and app · What does one lag mean in a daily count series?</strong></p>

<a id="lesson-19-2-step-6"></a>

## 6. Show how to apply the concept to a model

On a daily series one lag is the measurement for the preceding calendar day. Establish a regular date index before taking the previous row as yesterday’s value.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-19-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A lag describes earlier measurements using units of time.

The displayed estimate is for the entered count and channel. To show a sample proportion instead you would need to define which historical calls belong in its denominator.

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

<a id="quiz-19-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `history` to `[7, 2, 8, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-2.md) · [Fresh retry](practice/19-2.md). Move on when you can justify your output on a new case.

- [19.2.1 Build AR, MA, ARMA and Intermittent-Demand Baselines](01-build-ar-ma-arma-and-intermittent-demand-baselines.md)

[Chapter](../README.md) · [Home](../../README.md)

[Fit an ARIMA drift, seasonal regression, Kalman filter and VAR with changed-input checks](../forecast-origin-lab.md).

<a id="lesson-19-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Count calls per calendar day before constructing lagged values. A lag describes earlier measurements using units of time.

**Check your understanding.** What does one lag mean in a daily count series?

**Try it.** For illustrative daily call counts 8, 10 and 12, what do a last-value forecast and a three-day moving average predict next?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-19-2)

**You’re ready to continue when you can compare a last-observation forecast with a moving average** on the closing exercise and explain how you checked your answer.

**Next unit.** [19.2.1 · Build AR, MA, ARMA and Intermittent-Demand Baselines](01-build-ar-ma-arma-and-intermittent-demand-baselines.md#build-ar-ma-arma-and-intermittent-demand-baselines). There you will distinguish a lagged observation from a lagged forecast error.

<!-- learning-navigation: start 19.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 3 of 10 in this chapter**
> 📍 Course step 343 of 579 · Current lesson 19.2
>
> **[Next → 19.2.1 Build AR, MA, ARMA and Intermittent-Demand Baselines](01-build-ar-ma-arma-and-intermittent-demand-baselines.md#build-ar-ma-arma-and-intermittent-demand-baselines)**
>
> [← Previous · 19.1 Time Series Fundamentals](../01-time-series-fundamentals/README.md#time-series-fundamentals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-2)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/figures/19-2.png)

<!-- learning-navigation: end 19.2 bottom -->
