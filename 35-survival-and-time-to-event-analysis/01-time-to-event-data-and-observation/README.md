<!-- node-id: 35.1; role: topic -->
# Time-to-Event Data and Observation

**By the end of this unit, you can record when observation ended and whether the event was actually seen.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [35 Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis) → 35.1 Time-to-Event Data and Observation

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 35.1.1 | Section | [Define the Risk Set and Observation Window](01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window) |

**Build on the parent lesson.** [35 · Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis) introduces how to identify what a seven-day subscription flag leaves unknown about time to an event.

**Before you start.** Follow-up is the time a subject is observed. Censoring means observation ended before the event was seen. A risk set contains subjects still observed and event-free at a stated time. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Time-to-Event Data and Observation](#lesson-35-1-part-1) · [2. Work it out · Record when observation ended and whether the event was actually seen](#lesson-35-1-part-2) · [3. Model and app · How does an incomplete observation window differ from a recorded negative?](#lesson-35-1-part-3) · [Practice and answers](#lesson-35-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 35.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 2 of 7 in this chapter**
> 📍 Course step 531 of 579 · Current lesson 35.1
>
> **[Next → 35.1.1 Define the Risk Set and Observation Window](01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window)**
>
> [← Previous · 35 Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-1)

<!-- learning-navigation: end 35.1 top -->

</details>

<a id="lesson-35-1-part-1"></a>

<p class="lesson-band"><strong>Topic 35.1 / Steps 1–3 · Time-to-Event Data and Observation</strong></p>

<a id="lesson-35-1-step-1"></a>

## 1. Introduction: build intuition

A person leaves follow-up on day three without an observed event. What do we learn from a machine still running?

A call still inside its observation window may later subscribe.

<a id="lesson-35-1-step-2"></a>

## 2. What it is and why it matters

Five machines enter a maintenance study. Two are still operating when observation ends. Each of their records establishes a lower bound on lifetime. Treating its last day as a failure biases the estimate downward. Independent censoring conditional on the modeled variables is an assumption.

**In the shared project.** Time-to-event analysis asks how long until a defined event. Censoring means observation ends before the exact event time is known. A risk set consists of units still eligible to experience the event at a given time.

<a id="lesson-35-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use event-time methods when timing and follow-up are recorded. A seven-day yes-or-no flag alone cannot specify every event time.

Define time origin, observation end and event indicator when people have unequal follow-up.

<a id="lesson-35-1-part-2"></a>

<p class="lesson-band"><strong>Topic 35.1 / Steps 4–5 · Work it out · Record when observation ended and whether the event was actually seen</strong></p>

<a id="lesson-35-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![observed = [1, 0, 1, 1, 0] gives 3 failures among 5.](../../assets/figures/35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/figures/35-1.png)

Follow the input into the calculation. Keep both follow-up duration and the event indicator for each asset.

<a id="lesson-35-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A person leaves follow-up on day three without an observed event. Use this case to record when observation ended and whether the event was actually seen.

**Worked reasoning.** Record three days of observation and an indicator that the event was not seen. Their later outcome remains unknown.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 35.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>observed</code> | <code>[1, 0, 1, 1, 0]</code> |
| Terminal · final line | <code>3 failures among 5</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/examples/35-1.py`. [Open the script](examples/35-1.py).

```python
observed = [1, 0, 1, 1, 0]
print(sum(observed), 'failures among',len(observed))
```

Expected output

```text
3 failures among 5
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

<a id="lesson-35-1-part-3"></a>

<p class="lesson-band"><strong>Topic 35.1 / Steps 6–7 · Model and app · How does an incomplete observation window differ from a recorded negative?</strong></p>

<a id="lesson-35-1-step-6"></a>

## 6. Show how to apply the concept to a model

A call still inside its observation window may later subscribe. Distinguish incomplete follow-up from an observed negative.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-35-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Distinguish incomplete follow-up from an observed negative.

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

<a id="quiz-35-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `observed` to `[0, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-1.md) · [Fresh retry](practice/35-1.md). Move on when you can justify your output on a new case.

- [35.1.1 Define the Risk Set and Observation Window](01-define-the-risk-set-and-observation-window.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-35-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A call still inside its observation window may later subscribe. Distinguish incomplete follow-up from an observed negative.

**Check your understanding.** How does an incomplete observation window differ from a recorded negative?

**Try it.** If follow-up ends before a customer subscribes, what must a time-to-event record retain?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-35-1)

**You’re ready to continue when you can record when observation ended and whether the event was actually seen** on the closing exercise and explain how you checked your answer.

**Next unit.** [35.1.1 · Define the Risk Set and Observation Window](01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window). There you will identify who is still observed and at risk just before an event time.

<!-- learning-navigation: start 35.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 2 of 7 in this chapter**
> 📍 Course step 531 of 579 · Current lesson 35.1
>
> **[Next → 35.1.1 Define the Risk Set and Observation Window](01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window)**
>
> [← Previous · 35 Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-1)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/figures/35-1.png)

<!-- learning-navigation: end 35.1 bottom -->
