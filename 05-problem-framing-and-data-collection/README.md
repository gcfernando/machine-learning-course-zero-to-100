<!-- node-id: 5; role: chapter -->
# Problem framing and data collection

**By the end of this unit, you can recognize fields that would give a pre-call prediction information from the future.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 5.1 | Topic | [Define the decision before fitting a model](01-problem-definition/README.md#define-the-decision-before-fitting-a-model) |
| 5.2 | Topic | [Collect data for a declared observation](02-data-collection/README.md#collect-data-for-a-declared-observation) |

[Companion files, figures and worked solutions](../docs/companion-files/05.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Problem framing and data collection](#lesson-5-part-1) · [2. Work it out · Recognize fields that would give a pre-call prediction information from the future](#lesson-5-part-2) · [3. Model and app · What is one row in the project?](#lesson-5-part-3) · [Practice and answers](#lesson-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 1 of 16 in this chapter**
> 📍 Course step 77 of 579 · Current chapter overview 5
>
> **[Next → 5.1 Define the decision before fitting a model](01-problem-definition/README.md#define-the-decision-before-fitting-a-model)**
>
> [← Previous · 4.5.1 Write a decision brief before fitting](../04-machine-learning-fundamentals/05-lifecycle/01-decide-if-ml-is-needed.md#write-a-decision-brief-before-fitting)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 5 top -->

</details>

<a id="lesson-5-part-1"></a>

<p class="lesson-band"><strong>Chapter 5 / Steps 1–3 · Problem framing and data collection</strong></p>

<a id="lesson-5-step-1"></a>

## 1. Introduction: build intuition

A team wants a useful prediction before placing a call. A spreadsheet arrives with the eventual length of the call already filled in.

A January 1 opportunity has an outcome recorded on January 11. Which date belongs in the input record?

<a id="lesson-5-step-2"></a>

## 2. What it is and why it matters

The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

**Chapter guide and learning sequence**

> [!NOTE]
> Who makes a decision, what can change, and what information exists in time? Begin with a delivery dispatcher who can inspect a small number of orders. State the target, unit, timeline and error costs before collecting a dataset. Complete the [Python first steps](../32-getting-started-from-zero/README.md) and [tables and arrays](../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/README.md) before running code.

1. [Define the problem](01-problem-definition/README.md). Work through decision ownership, target, costs, constraints and the prediction timeline.
2. [Collect suitable data](02-data-collection/README.md). Work through sources, versions, labeling, quality, governance, as-of data and safe joins.

Every topic and section has its own example, diagram, executable code, practical task, separate key and retry. Study-time estimate is four to six hours. At the chapter checkpoint, draft a one-page contract for a new setting such as bicycle repairs. Identify the observation, cutoff, available features, later label, capacity, error costs and an excluded future field. Then use a three-row lookup to demonstrate how duplicate keys change row count and how the checked join catches them. Verify against the section keys and repeat tomorrow on another setting.

[Shared pre-call data contract](../projects/pre-call/README.md) · [Safe joins and experiment audit](../projects/data-audit/README.md) · [Sources](sources.md) · [Review evidence](review.md) · [Home](../README.md)

<a id="lesson-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Frame the prediction around a decision that someone can take before an outcome occurs. A retrospective explanation has a different information boundary.

Frame a question around an identifiable event before collecting explanatory fields.

Exclude eventual call duration from fitting. On this synthetic file it reveals the outcome after the event. Including it would produce a misleading test of pre-call prediction.

<a id="lesson-5-part-2"></a>

<p class="lesson-band"><strong>Chapter 5 / Steps 4–5 · Work it out · Recognize fields that would give a pre-call prediction information from the future</strong></p>

<a id="lesson-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

<a id="lesson-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** While a phone is still ringing, can anyone know the final call duration?

**Worked reasoning.** Leave that field out even if it is perfectly filled in the historical file.

**Work it through on paper.** Record both dates with distinct meanings. On January 1 the channel and earlier contacts are available. Ten days later the recorded outcome can be used to evaluate that earlier decision.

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

<a id="lesson-5-part-3"></a>

<p class="lesson-band"><strong>Chapter 5 / Steps 6–7 · Model and app · What is one row in the project?</strong></p>

<a id="lesson-5-step-6"></a>

## 6. Show how to apply the concept to a model

Exclude eventual call duration from fitting. On this synthetic file it reveals the outcome after the event. Including it would produce a misleading test of pre-call prediction.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Frame a question around an identifiable event before collecting explanatory fields.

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

<a id="lesson-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Frame a question around an identifiable event before collecting explanatory fields.

**Check your understanding.** What is one row in the project?

**Try it.** A table includes call duration and the result of the call. Which question makes both unusable as input at serving time?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-5)

**You’re ready to continue when you can recognize fields that would give a pre-call prediction information from the future** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.1 · Problem Definition](01-problem-definition/README.md#define-the-decision-before-fitting-a-model). There you will describe the user, action and deadline for a proposed prediction.

<!-- learning-navigation: start 5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 1 of 16 in this chapter**
> 📍 Course step 77 of 579 · Current chapter overview 5
>
> **[Next → 5.1 Define the decision before fitting a model](01-problem-definition/README.md#define-the-decision-before-fitting-a-model)**
>
> [← Previous · 4.5.1 Write a decision brief before fitting](../04-machine-learning-fundamentals/05-lifecycle/01-decide-if-ml-is-needed.md#write-a-decision-brief-before-fitting)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 5 bottom -->
