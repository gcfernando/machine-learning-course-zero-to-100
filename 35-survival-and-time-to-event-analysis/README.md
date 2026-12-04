<!-- node-id: 35; role: chapter -->
# Survival and Time-to-Event Analysis

**By the end of this unit, you can identify what a seven-day subscription flag leaves unknown about time to an event.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 35.1 | Topic | [Time-to-Event Data and Observation](01-time-to-event-data-and-observation/README.md#time-to-event-data-and-observation) |
| 35.2 | Topic | [Estimation and Modeling](02-estimation-and-modeling/README.md#estimation-and-modeling) |
| 35.3 | Topic | [Evaluation Under Censoring](03-evaluation-under-censoring/README.md#evaluation-under-censoring) |

[Companion files, figures and worked solutions](../docs/companion-files/35.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** Follow-up is the time a subject is observed. Censoring means observation ended before the event was seen. A risk set contains subjects still observed and event-free at a stated time. [Revisit 3.1 · Probability Theory](../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Survival and Time-to-Event Analysis](#lesson-35-part-1) · [2. Work it out · Identify what a seven-day subscription flag leaves unknown about time to an event](#lesson-35-part-2) · [3. Model and app · What time information is actually given by the seven-day target?](#lesson-35-part-3) · [Practice and answers](#lesson-35-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 35 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 1 of 7 in this chapter**
> 📍 Course step 530 of 579 · Current chapter overview 35
>
> **[Next → 35.1 Time-to-Event Data and Observation](01-time-to-event-data-and-observation/README.md#time-to-event-data-and-observation)**
>
> [← Previous · 34.4.3 Return a Set of Plausible Classes](../34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 35 top -->

</details>

<a id="lesson-35-part-1"></a>

<p class="lesson-band"><strong>Chapter 35 / Steps 1–3 · Survival and Time-to-Event Analysis</strong></p>

<a id="lesson-35-step-1"></a>

## 1. Introduction: build intuition

You know a customer subscribed within seven days. Do you know the hour, the day, or just a window?

A row says a customer subscribed within seven days. Does that tell you their exact waiting time?

<a id="lesson-35-step-2"></a>

## 2. What it is and why it matters

Time-to-event analysis asks how long until a defined event. Censoring means observation ends before the exact event time is known. A risk set consists of units still eligible to experience the event at a given time.

**Chapter guide and learning sequence**

> [!NOTE]
> Follow a fleet from entry until failure or the end of observation. Work through risk sets by hand before fitting the model.

- [35.1 Time-to-Event Data and Observation](01-time-to-event-data-and-observation/README.md)
- [35.1.1 Define the Risk Set and Observation Window](01-time-to-event-data-and-observation/01-define-the-risk-set-and-observation-window.md)
- [35.2 Estimation and Modeling](02-estimation-and-modeling/README.md)
- [35.2.1 Estimate Survival and Fit a Cox Model](02-estimation-and-modeling/01-estimate-survival-and-fit-a-cox-model.md)
- [35.3 Evaluation Under Censoring](03-evaluation-under-censoring/README.md)
- [35.3.1 Compare Models at a Declared Horizon](03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md)

[Fit a one-variable Cox model and compute the Kaplan–Meier curve](fleet.py).

## Sources and review

[scikit-survival evaluation guide](https://scikit-survival.readthedocs.io/en/stable/user_guide/evaluating-survival-models.html).

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

## Interpreting the fitted fleet lab

The eight-asset lab estimates an in-sample Kaplan–Meier curve and a one-covariate Cox model. It assumes common entry at day zero, distinct observed exit times, a fixed baseline maintenance indicator and non-informative censoring conditional on the modeled covariate. The Cox interpretation also assumes a proportional hazard ratio over follow-up. Its fitted curves support a calculation check on this fixture. Generalization and model comparison require separate evaluation data and a censoring model with support through the declared horizon. The maintenance indicator is an observational feature, so its fitted association alone supplies no causal treatment-effect claim.

[Evaluate two frozen predictors on80held-out machines](heldout-comparison.md),including censoring support,IPCW Brier,discrimination,calibration andindependent arithmetic checks.

<a id="lesson-35-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use event-time methods when timing and follow-up are recorded. A seven-day yes-or-no flag alone cannot specify every event time.

Use time-to-event methods for event timing with incomplete follow-up. A seven-day flag answers a different question.

Ask whether the table records the exact time someone subscribed.

Exclude eventual call duration from fitting. On this synthetic file it reveals the outcome after the event. Including it would produce a misleading test of pre-call prediction.

<a id="lesson-35-part-2"></a>

<p class="lesson-band"><strong>Chapter 35 / Steps 4–5 · Work it out · Identify what a seven-day subscription flag leaves unknown about time to an event</strong></p>

<a id="lesson-35-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

<a id="lesson-35-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Knowing that someone subscribed within a week narrows the time to a window. Use this case to identify what a seven-day subscription flag leaves unknown about time to an event.

**Worked reasoning.** It does not say on which day the subscription occurred.

**Work it through on paper.** The event falls somewhere in the outcome window. Its release date tells you when the label became available, which is a different quantity. A time-to-event analysis needs an appropriate event or censoring record.

**Manual calculation or check.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../projects/pre-call/course_cases.py)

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

<a id="lesson-35-part-3"></a>

<p class="lesson-band"><strong>Chapter 35 / Steps 6–7 · Model and app · What time information is actually given by the seven-day target?</strong></p>

<a id="lesson-35-step-6"></a>

## 6. Show how to apply the concept to a model

Exclude eventual call duration from fitting. On this synthetic file it reveals the outcome after the event. Including it would produce a misleading test of pre-call prediction.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-35-step-7"></a>

## 7. Show the complete client-application-to-model flow

A yes within seven days only locates the event within a window.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-35-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Ask whether the table records the exact time someone subscribed. A yes within seven days only locates the event within a window.

**Check your understanding.** What time information is actually given by the seven-day target?

**Try it.** A seven-day positive flag is available, but the exact subscription instant is absent. What event-time information can you actually claim?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-35)

**You’re ready to continue when you can identify what a seven-day subscription flag leaves unknown about time to an event** on the closing exercise and explain how you checked your answer.

**Next unit.** [35.1 · Time-to-Event Data and Observation](01-time-to-event-data-and-observation/README.md#time-to-event-data-and-observation). There you will record when observation ended and whether the event was actually seen.

<!-- learning-navigation: start 35 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 1 of 7 in this chapter**
> 📍 Course step 530 of 579 · Current chapter overview 35
>
> **[Next → 35.1 Time-to-Event Data and Observation](01-time-to-event-data-and-observation/README.md#time-to-event-data-and-observation)**
>
> [← Previous · 34.4.3 Return a Set of Plausible Classes](../34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 35 bottom -->
