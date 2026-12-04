<!-- node-id: 35.2.1; role: section -->
# Estimate Survival and Fit a Cox Model

**By the end of this unit, you can update a survival estimate after an event in a known risk set.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [35 Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis) → [35.2 Estimation and Modeling](README.md#estimation-and-modeling) → 35.2.1 Estimate Survival and Fit a Cox Model

**Build on the parent lesson.** [35.2 · Estimation and Modeling](README.md#estimation-and-modeling) introduces how to identify the times and indicators needed to estimate a survival curve.

**Before you start.** Follow-up is the time a subject is observed. Censoring means observation ended before the event was seen. A risk set contains subjects still observed and event-free at a stated time. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Estimate Survival and Fit a Cox Model](#lesson-35-2-1-part-1) · [2. Work it out · Update a survival estimate after an event in a known risk set](#lesson-35-2-1-part-2) · [3. Model and app · Why would using call duration as the duration for a Cox subscription model be misleading?](#lesson-35-2-1-part-3) · [Practice and answers](#lesson-35-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 35.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 5 of 7 in this chapter**
> 📍 Course step 534 of 579 · Current lesson 35.2.1
>
> **[Next → 35.3 Evaluation Under Censoring](../03-evaluation-under-censoring/README.md#evaluation-under-censoring)**
>
> [← Previous · 35.2 Estimation and Modeling](README.md#estimation-and-modeling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-2-1)

<!-- learning-navigation: end 35.2.1 top -->

</details>

<a id="lesson-35-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 35.2.1 / Steps 1–3 · Estimate Survival and Fit a Cox Model</strong></p>

<a id="lesson-35-2-1-step-1"></a>

## 1. Introduction: build intuition

Four subjects are at risk immediately before one event with no simultaneous censoring. How does a Cox coefficient change relative hazard?

A Cox model needs durations and event indicators tied to a defined origin.

<a id="lesson-35-2-1-step-2"></a>

## 2. What it is and why it matters

For a binary maintenance indicator x, a Cox model uses h(t|x)=h0(t) exp(beta*x). The partial likelihood compares each failing unit with the contemporaneous risk set, allowing estimation without a specified baseline hazard. A coefficient can describe an association without establishing a treatment effect.

**In the shared project.** Time-to-event analysis asks how long until a defined event. Censoring means observation ends before the exact event time is known. A risk set consists of units still eligible to experience the event at a given time.

<a id="lesson-35-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use event-time methods when timing and follow-up are recorded. A seven-day yes-or-no flag alone cannot specify every event time.

Use Kaplan–Meier for a survival curve and examine proportional-hazards assumptions before interpreting a Cox model.

<a id="lesson-35-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 35.2.1 / Steps 4–5 · Work it out · Update a survival estimate after an event in a known risk set</strong></p>

<a id="lesson-35-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![beta = 0.693147 gives 2.0.](../../assets/figures/35-survival-and-time-to-event-analysis/02-estimation-and-modeling/figures/35-2-1.png)

Follow the input into the calculation. A twofold hazard is an instantaneous rate ratio. It does not imply twice the probability of failure by day five. Fit a coefficient in the chapter lab.

<a id="lesson-35-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Four subjects are at risk immediately before one event with no simultaneous censoring. Use this case to update a survival estimate after an event in a known risk set.

**Worked reasoning.** Three of the four survive that step, so multiply the preceding survival estimate by three quarters.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 35.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>beta</code> | <code>0.693147</code> |
| Terminal · final line | <code>2.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 35-survival-and-time-to-event-analysis/02-estimation-and-modeling/examples/35-2-1.py`. [Open the script](examples/35-2-1.py).

```python
beta = 0.693147
import math
print(round(math.exp(beta),2))
```

Expected output

```text
2.0
```

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-35-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 35.2.1 / Steps 6–7 · Model and app · Why would using call duration as the duration for a Cox subscription model be misleading?</strong></p>

<a id="lesson-35-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A Cox model needs durations and event indicators tied to a defined origin. Call duration in seconds measures a different event altogether.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-35-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Call duration in seconds measures a different event altogether.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-35-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `beta` to `-0.693147`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-2-1.md) · [Fresh retry](practice/35-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-35-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A Cox model needs durations and event indicators tied to a defined origin. Call duration in seconds measures a different event altogether.

**Check your understanding.** Why would using call duration as the duration for a Cox subscription model be misleading?

**Try it.** In a toy risk set of five people, one event occurs with no simultaneous censoring. What multiplier updates the Kaplan–Meier survival estimate?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-35-2-1)

**You’re ready to continue when you can update a survival estimate after an event in a known risk set** on the closing exercise and explain how you checked your answer.

**Next unit.** [35.3 · Evaluation Under Censoring](../03-evaluation-under-censoring/README.md#evaluation-under-censoring). There you will distinguish confirmed survival to a horizon from ending observation early.

<!-- learning-navigation: start 35.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 5 of 7 in this chapter**
> 📍 Course step 534 of 579 · Current lesson 35.2.1
>
> **[Next → 35.3 Evaluation Under Censoring](../03-evaluation-under-censoring/README.md#evaluation-under-censoring)**
>
> [← Previous · 35.2 Estimation and Modeling](README.md#estimation-and-modeling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-2-1)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/02-estimation-and-modeling/figures/35-2-1.png)

<!-- learning-navigation: end 35.2.1 bottom -->
