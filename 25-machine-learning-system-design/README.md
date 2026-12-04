<!-- node-id: 25; role: chapter -->
# Machine learning system design

**By the end of this unit, you can trace a decision deadline through the pieces of a prediction service.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 25.1 | Topic | [Design the decision and its interfaces](01-design-process/README.md#design-the-decision-and-its-interfaces) |
| 25.2 | Topic | [Choose batch,online or streaming by the deadline](02-patterns/README.md#choose-batchonline-or-streaming-by-the-deadline) |
| 25.3 | Topic | [Keep online and historical features consistent](03-data-infrastructure/README.md#keep-online-and-historical-features-consistent) |
| 25.4 | Topic | [Specify reliability,cost and ownership](04-service-requirements/README.md#specify-reliabilitycost-and-ownership) |
| 25.5 | Topic | [Apply one design method to different use cases](05-case-studies/README.md#apply-one-design-method-to-different-use-cases) |

[Companion files, figures and worked solutions](../docs/companion-files/25.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A system consists of components that exchange data. An interface states what each component accepts and returns. [Revisit 5.1.4 · Constraints and Assumptions](../05-problem-framing-and-data-collection/01-problem-definition/04-make-constraints-measurable.md#make-constraints-measurable).

<!-- unit-reading-map -->

**In this unit**

[1. Machine learning system design](#lesson-25-part-1) · [2. Work it out · Trace a decision deadline through the pieces of a prediction service](#lesson-25-part-2) · [3. Model and app · What deadline makes the pre-call service useful?](#lesson-25-part-3) · [Practice and answers](#lesson-25-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 25 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 1 of 7 in this chapter**
> 📍 Course step 416 of 579 · Current chapter overview 25
>
> **[Next → 25.1 Design the decision and its interfaces](01-design-process/README.md#design-the-decision-and-its-interfaces)**
>
> [← Previous · 24.7 Applications and Tools](../24-reinforcement-learning/07-applications-and-tools/README.md#applications-and-tools)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 25 top -->

</details>

<a id="lesson-25-part-1"></a>

<p class="lesson-band"><strong>Chapter 25 / Steps 1–3 · Machine learning system design</strong></p>

<a id="lesson-25-step-1"></a>

## 1. Introduction: build intuition

A browser user needs the result before placing a call. A training report produced tomorrow cannot answer today's request.

The user presses Estimate twice with the same count, channel and saved model version. What behavior should the interface support?

<a id="lesson-25-step-2"></a>

## 2. What it is and why it matters

System design specifies which component owns each step, the data each accepts or returns and the time available. Latency is elapsed time for one request; throughput counts requests completed per time unit.

**Chapter guide and learning sequence**

> [!NOTE]
> How does a prediction become a reliable decision? Begin after [problem framing](../05-problem-framing-and-data-collection/README.md),[split contracts](../09-data-splitting-validation-strategy-and-data-leakage/README.md) and [responsible-AI boundaries](../17-responsible-ai-fairness-privacy-and-security/README.md). Code examples use standard Python only.

1. [Design process](01-design-process/README.md)
2. [Architectural patterns](02-patterns/README.md)
3. [Data infrastructure](03-data-infrastructure/README.md)
4. [Service requirements and capacity](04-service-requirements/README.md)
5. [Case studies](05-case-studies/README.md)

Six instructional units cover interfaces,cache freshness,point-in-time features,service indicators,queue backpressure and a multi-stage feed. Study estimate is two to four hours. At the checkpoint,draw a decision-to-outcome dataflow,calculate capacity,simulate an overloaded queue and explain the recovery contract. Repeat with the fresh cases tomorrow.

[Local HTTP service](../projects/pre-call/serving.md) · [Replay and delayed outcomes](../projects/operations/README.md) · [Sources](sources.md) · [Review](review.md) · [Home](../README.md)

<a id="lesson-25-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start design with the decision deadline and contract. More components can increase cost or delay without improving the user’s decision.

Design outward from the decision, deadline and failure behavior before selecting a platform.

Start with what the user must decide before designing the service: enter two known facts and receive a probability before contact.

Run input checks ahead of the stored imputer and encoder. Reject impossible values before they can be given a plausible-looking probability.

<a id="lesson-25-part-2"></a>

<p class="lesson-band"><strong>Chapter 25 / Steps 4–5 · Work it out · Trace a decision deadline through the pieces of a prediction service</strong></p>

<a id="lesson-25-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

<a id="lesson-25-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Start at the moment the operator needs an answer. Use this case to trace a decision deadline through the pieces of a prediction service.

**Worked reasoning.** Allow time for input validation, scoring and returning the response. A correct answer arriving after the call cannot guide that call.

**Work it through on paper.** Both requests describe the same inputs to the frozen scorer. Compare their probability, decision and version. If one request fails, clear the old display so an earlier answer cannot look current.

**Manual calculation or check.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

<a id="lesson-25-part-3"></a>

<p class="lesson-band"><strong>Chapter 25 / Steps 6–7 · Model and app · What deadline makes the pre-call service useful?</strong></p>

<a id="lesson-25-step-6"></a>

## 6. Show how to apply the concept to a model

Run input checks ahead of the stored imputer and encoder. Reject impossible values before they can be given a plausible-looking probability.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-25-step-7"></a>

## 7. Show the complete client-application-to-model flow

Start with what the user must decide before designing the service: enter two known facts and receive a probability before contact.

First submit the valid request. A negative count is stopped by the form; sending it directly to the API produces a validation error before scoring.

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

<a id="lesson-25-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Start with what the user must decide before designing the service: enter two known facts and receive a probability before contact.

**Check your understanding.** What deadline makes the pre-call service useful?

**Try it.** A customer’s valid request must receive a response before the operator places a call. Which system decision follows from that deadline?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-25)

**You’re ready to continue when you can trace a decision deadline through the pieces of a prediction service** on the closing exercise and explain how you checked your answer.

**Next unit.** [25.1 · System Design Process](01-design-process/README.md#design-the-decision-and-its-interfaces). There you will specify who owns the score, action and response fields in a design.

<!-- learning-navigation: start 25 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 1 of 7 in this chapter**
> 📍 Course step 416 of 579 · Current chapter overview 25
>
> **[Next → 25.1 Design the decision and its interfaces](01-design-process/README.md#design-the-decision-and-its-interfaces)**
>
> [← Previous · 24.7 Applications and Tools](../24-reinforcement-learning/07-applications-and-tools/README.md#applications-and-tools)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 25 bottom -->
