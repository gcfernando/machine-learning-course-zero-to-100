<!-- node-id: 35.1.1; role: section -->
# Define the Risk Set and Observation Window

**By the end of this unit, you can identify who is still observed and at risk just before an event time.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [35 Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis) → [35.1 Time-to-Event Data and Observation](README.md#time-to-event-data-and-observation) → 35.1.1 Define the Risk Set and Observation Window

**Build on the parent lesson.** [35.1 · Time-to-Event Data and Observation](README.md#time-to-event-data-and-observation) introduces how to record when observation ended and whether the event was actually seen.

**Before you start.** Follow-up is the time a subject is observed. Censoring means observation ended before the event was seen. A risk set contains subjects still observed and event-free at a stated time. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Define the Risk Set and Observation Window](#lesson-35-1-1-part-1) · [2. Work it out · Identify who is still observed and at risk just before an event time](#lesson-35-1-1-part-2) · [3. Model and app · Can the exact risk set at every event time be recovered from this binary flag?](#lesson-35-1-1-part-3) · [Practice and answers](#lesson-35-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 35.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 3 of 7 in this chapter**
> 📍 Course step 532 of 579 · Current lesson 35.1.1
>
> **[Next → 35.2 Estimation and Modeling](../02-estimation-and-modeling/README.md#estimation-and-modeling)**
>
> [← Previous · 35.1 Time-to-Event Data and Observation](README.md#time-to-event-data-and-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-1-1)

<!-- learning-navigation: end 35.1.1 top -->

</details>

<a id="lesson-35-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 35.1.1 / Steps 1–3 · Define the Risk Set and Observation Window</strong></p>

<a id="lesson-35-1-1-step-1"></a>

## 1. Introduction: build intuition

A person last observed on day two cannot contribute to the risk set on day five. Which machines can fail at day three?

The risk set contains people still under observation and event-free just before a chosen time.

<a id="lesson-35-1-1-step-2"></a>

## 2. What it is and why it matters

Units enter at different times. With entry strictly before the instant and exit at or after it, a unit censored at the instant belongs in the risk set just before events are counted. Fix this convention when multiple timestamps coincide.

**In the shared project.** Time-to-event analysis asks how long until a defined event. Censoring means observation ends before the exact event time is known. A risk set consists of units still eligible to experience the event at a given time.

<a id="lesson-35-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use event-time methods when timing and follow-up are recorded. A seven-day yes-or-no flag alone cannot specify every event time.

Construct a risk set immediately before each event using only subjects still under observation and event-free.

<a id="lesson-35-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 35.1.1 / Steps 4–5 · Work it out · Identify who is still observed and at risk just before an event time</strong></p>

<a id="lesson-35-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

**Miniature example.**

![day = 3 gives 2.](../../assets/figures/35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/figures/35-1-1.png)

Follow the input into the calculation. Drawing the three intervals lets you see exactly where the study observes each machine.

<a id="lesson-35-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A person last observed on day two cannot contribute to the risk set on day five. Use this case to identify who is still observed and at risk just before an event time.

**Worked reasoning.** Include only people still under observation and event-free just before that time.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 35.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>day</code> | <code>3</code> |
| Line 2 · <code>intervals</code> | <code>[[0, 3], [2, 5], [3, 4]]</code> |
| Terminal · final line | <code>2</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/examples/35-1-1.py`. [Open the script](examples/35-1-1.py).

```python
day = 3
intervals=[(0,3),(2,5),(3,4)]
print(sum(entry<day<=exit for entry,exit in intervals))
```

Expected output

```text
2
```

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

<a id="lesson-35-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 35.1.1 / Steps 6–7 · Model and app · Can the exact risk set at every event time be recovered from this binary flag?</strong></p>

<a id="lesson-35-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

The risk set contains people still under observation and event-free just before a chosen time. The binary window alone cannot reconstruct every event time.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-35-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The binary window alone cannot reconstruct every event time.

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

<a id="quiz-35-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `day` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-1-1.md) · [Fresh retry](practice/35-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-35-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The risk set contains people still under observation and event-free just before a chosen time. The binary window alone cannot reconstruct every event time.

**Check your understanding.** Can the exact risk set at every event time be recovered from this binary flag?

**Try it.** A customer exits observation at day 2. Can that customer remain in the risk set just before a day-4 event?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-35-1-1)

**You’re ready to continue when you can identify who is still observed and at risk just before an event time** on the closing exercise and explain how you checked your answer.

**Next unit.** [35.2 · Estimation and Modeling](../02-estimation-and-modeling/README.md#estimation-and-modeling). There you will identify the times and indicators needed to estimate a survival curve.

<!-- learning-navigation: start 35.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 3 of 7 in this chapter**
> 📍 Course step 532 of 579 · Current lesson 35.1.1
>
> **[Next → 35.2 Estimation and Modeling](../02-estimation-and-modeling/README.md#estimation-and-modeling)**
>
> [← Previous · 35.1 Time-to-Event Data and Observation](README.md#time-to-event-data-and-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-1-1)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/figures/35-1-1.png)

<!-- learning-navigation: end 35.1.1 bottom -->
