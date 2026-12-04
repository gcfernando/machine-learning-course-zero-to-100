<!-- node-id: 35.2; role: topic -->
# Estimation and Modeling

**By the end of this unit, you can identify the times and indicators needed to estimate a survival curve.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [35 Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis) → 35.2 Estimation and Modeling

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 35.2.1 | Section | [Estimate Survival and Fit a Cox Model](01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model) |

**Build on the parent lesson.** [35 · Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis) introduces how to identify what a seven-day subscription flag leaves unknown about time to an event.

**Before you start.** Follow-up is the time a subject is observed. Censoring means observation ended before the event was seen. A risk set contains subjects still observed and event-free at a stated time. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Estimation and Modeling](#lesson-35-2-part-1) · [2. Work it out · Identify the times and indicators needed to estimate a survival curve](#lesson-35-2-part-2) · [3. Model and app · Why isn't the label release time a usable timestamp for the subscription event?](#lesson-35-2-part-3) · [Practice and answers](#lesson-35-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 35.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 4 of 7 in this chapter**
> 📍 Course step 533 of 579 · Current lesson 35.2
>
> **[Next → 35.2.1 Estimate Survival and Fit a Cox Model](01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model)**
>
> [← Previous · 35.1.1 Define the Risk Set and Observation Window](../01-time-to-event-data-and-observation/01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-2)

<!-- learning-navigation: end 35.2 top -->

</details>

<a id="lesson-35-2-part-1"></a>

<p class="lesson-band"><strong>Topic 35.2 / Steps 1–3 · Estimation and Modeling</strong></p>

<a id="lesson-35-2-step-1"></a>

## 1. Introduction: build intuition

For each subject record the observation start, the event or last-observed time, and whether an event occurred. How do successive conditional chances combine?

Estimating a survival curve requires event or censoring times.

<a id="lesson-35-2-step-2"></a>

## 2. What it is and why it matters

Kaplan–Meier multiplies the fractions surviving each event time. Suppose five units enter, one fails, then one surviving unit is censored before the next failure. The first factor is 4/5. Three units remain at risk for the second event.

**In the shared project.** Time-to-event analysis asks how long until a defined event. Censoring means observation ends before the exact event time is known. A risk set consists of units still eligible to experience the event at a given time.

<a id="lesson-35-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use event-time methods when timing and follow-up are recorded. A seven-day yes-or-no flag alone cannot specify every event time.

Choose survival estimators when event and censoring information supports the intended time scale.

<a id="lesson-35-2-part-2"></a>

<p class="lesson-band"><strong>Topic 35.2 / Steps 4–5 · Work it out · Identify the times and indicators needed to estimate a survival curve</strong></p>

<a id="lesson-35-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![next_risk = 3 gives 0.533.](../../assets/figures/35-survival-and-time-to-event-analysis/02-estimation-and-modeling/figures/35-2.png)

Follow the input into the calculation. Censoring reduces future risk sets. It causes no downward step at its own time.

<a id="lesson-35-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For each subject record the observation start, the event or last-observed time, and whether an event occurred. Use this case to identify the times and indicators needed to estimate a survival curve.

**Worked reasoning.** A binary flag alone cannot reconstruct every risk set.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 35.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>next_risk</code> | <code>3</code> |
| Terminal · final line | <code>0.533</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 35-survival-and-time-to-event-analysis/02-estimation-and-modeling/examples/35-2.py`. [Open the script](examples/35-2.py).

```python
next_risk = 3
print(round((4/5)*(1-1/next_risk),3))
```

Expected output

```text
0.533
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

<a id="lesson-35-2-part-3"></a>

<p class="lesson-band"><strong>Topic 35.2 / Steps 6–7 · Model and app · Why isn&#x27;t the label release time a usable timestamp for the subscription event?</strong></p>

<a id="lesson-35-2-step-6"></a>

## 6. Show how to apply the concept to a model

Estimating a survival curve requires event or censoring times. The label release time records availability rather than the moment of subscription.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-35-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The label release time records availability rather than the moment of subscription.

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

<a id="quiz-35-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `next_risk` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-2.md) · [Fresh retry](practice/35-2.md). Move on when you can justify your output on a new case.

- [35.2.1 Estimate Survival and Fit a Cox Model](01-estimate-survival-and-fit-a-cox-model.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-35-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Estimating a survival curve requires event or censoring times. The label release time records availability rather than the moment of subscription.

**Check your understanding.** Why isn't the label release time a usable timestamp for the subscription event?

**Try it.** What information would you need before fitting a survival curve to the call opportunities?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-35-2)

**You’re ready to continue when you can identify the times and indicators needed to estimate a survival curve** on the closing exercise and explain how you checked your answer.

**Next unit.** [35.2.1 · Estimate Survival and Fit a Cox Model](01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model). There you will update a survival estimate after an event in a known risk set.

<!-- learning-navigation: start 35.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 4 of 7 in this chapter**
> 📍 Course step 533 of 579 · Current lesson 35.2
>
> **[Next → 35.2.1 Estimate Survival and Fit a Cox Model](01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model)**
>
> [← Previous · 35.1.1 Define the Risk Set and Observation Window](../01-time-to-event-data-and-observation/01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-2)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/02-estimation-and-modeling/figures/35-2.png)

<!-- learning-navigation: end 35.2 bottom -->
