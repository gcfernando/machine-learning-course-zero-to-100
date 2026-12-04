<!-- node-id: 28; role: chapter -->
# Monitoring and maintenance

**By the end of this unit, you can separate immediately observable service signals from outcomes that arrive later.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 28.1 | Topic | [Monitor data,decisions,outcomes and service together](01-monitoring-signals/README.md#monitor-datadecisionsoutcomes-and-service-together) |
| 28.2 | Topic | [Choose a drift comparison with assumptions](02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions) |
| 28.3 | Topic | [Tie alerts to an owner and a response](03-alert-response/README.md#tie-alerts-to-an-owner-and-a-response) |
| 28.4 | Topic | [Validate a replacement before promotion](04-maintenance/README.md#validate-a-replacement-before-promotion) |
| 28.5 | Topic | [Draw a dashboard with honest denominators](05-visualization/README.md#draw-a-dashboard-with-honest-denominators) |
| 28.6 | Topic | [Choose tools around evidence and ownership](06-tools/README.md#choose-tools-around-evidence-and-ownership) |

[Companion files, figures and worked solutions](../docs/companion-files/28.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Monitoring and maintenance](#lesson-28-part-1) · [2. Work it out · Separate immediately observable service signals from outcomes that arrive later](#lesson-28-part-2) · [3. Model and app · Which checks are possible immediately and which depend on label maturity?](#lesson-28-part-3) · [Practice and answers](#lesson-28-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 1 of 12 in this chapter**
> 📍 Course step 444 of 579 · Current chapter overview 28
>
> **[Next → 28.1 Monitor data,decisions,outcomes and service together](01-monitoring-signals/README.md#monitor-datadecisionsoutcomes-and-service-together)**
>
> [← Previous · 27.7.1 Test Serving Failure Modes and Edge Deployment](../27-model-deployment-and-serving/07-serving-concerns/01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 28 top -->

</details>

<a id="lesson-28-part-1"></a>

<p class="lesson-band"><strong>Chapter 28 / Steps 1–3 · Monitoring and maintenance</strong></p>

<a id="lesson-28-step-1"></a>

## 1. Introduction: build intuition

The service returned a prediction this morning. Its true seven-day outcome is still in the future. What can be checked today?

A caller gets an estimate today. When can its error first contribute to a monitoring report?

<a id="lesson-28-step-2"></a>

## 2. What it is and why it matters

Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

**Chapter guide and learning sequence**

> [!NOTE]
> Which evidence would justify changing a live model? Begin after [system design](../25-machine-learning-system-design/README.md),[split contracts](../09-data-splitting-validation-strategy-and-data-leakage/README.md) and [recourse/privacy](../17-responsible-ai-fairness-privacy-and-security/README.md). Default examples are local CPU calculations and mock records.

1. [Monitoring signals and late-label matching](01-monitoring-signals/README.md)
2. [Drift comparisons](02-drift-methods/README.md)
3. [Alerts and delayed-label triage](03-alert-response/README.md)
4. [Maintenance and promotion](04-maintenance/README.md)
5. [Visualization](05-visualization/README.md)
6. [Tool choices](06-tools/README.md)

Eleven instructional units include explanations,diagrams,code,practical tasks,keys and retries. Study estimate is four to six hours. At the checkpoint,reconcile six frozen predictions with four labels andtwo pending cases,replay a label safely,investigate a drift alert andjustify an approved recovery. Reattempt with the fresh cases tomorrow.

Run `python projects/pre-call/monitor.py` from the course root using the pinned review environment. It uses the approved artifact digest andthe same local HTTP prediction logic as the pre-call service. The [observed report](evidence/pre-call-monitor.json) contains99requests,96unique predictions andthree reporting snapshots. Dayzero has5predictions andno labels;day16has35of96labels;day26has96of96. The [operations lab](../projects/operations/README.md) separately demonstrates interrupted batch replay,tracked rejects andthe required six-prediction/four-label fixture.

[Sources](sources.md) · [Review](review.md) · [Home](../README.md)

<a id="lesson-28-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Monitor immediately observable service behavior and later outcome quality on their respective timelines.

A score is immediate and its answer arrives later.

Exclude eventual call duration from fitting. On this synthetic file it reveals the outcome after the event. Including it would produce a misleading test of pre-call prediction.

<a id="lesson-28-part-2"></a>

<p class="lesson-band"><strong>Chapter 28 / Steps 4–5 · Work it out · Separate immediately observable service signals from outcomes that arrive later</strong></p>

<a id="lesson-28-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

<a id="lesson-28-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** At request time you can count requests and errors. Use this case to separate immediately observable service signals from outcomes that arrive later.

**Worked reasoning.** The seven-day subscription label cannot be scored until its observation window and reporting process permit it.

**Work it through on paper.** Wait for its outcome to be recorded and join it to the original prediction identity. Until then, count it among pending outcomes and report the fraction of cases with known answers.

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

<a id="lesson-28-part-3"></a>

<p class="lesson-band"><strong>Chapter 28 / Steps 6–7 · Model and app · Which checks are possible immediately and which depend on label maturity?</strong></p>

<a id="lesson-28-step-6"></a>

## 6. Show how to apply the concept to a model

Exclude eventual call duration from fitting. On this synthetic file it reveals the outcome after the event. Including it would produce a misleading test of pre-call prediction.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-step-7"></a>

## 7. Show the complete client-application-to-model flow

A monitoring report needs a clock for each.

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

<a id="lesson-28-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A score is immediate and its answer arrives later. A monitoring report needs a clock for each.

**Check your understanding.** Which checks are possible immediately and which depend on label maturity?

**Try it.** What can you monitor immediately after serving and what must wait for labels?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-28)

**You’re ready to continue when you can separate immediately observable service signals from outcomes that arrive later** on the closing exercise and explain how you checked your answer.

**Next unit.** [28.1 · What to Monitor](01-monitoring-signals/README.md#monitor-datadecisionsoutcomes-and-service-together). There you will report how many predictions are actually covered by an outcome metric.

<!-- learning-navigation: start 28 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 1 of 12 in this chapter**
> 📍 Course step 444 of 579 · Current chapter overview 28
>
> **[Next → 28.1 Monitor data,decisions,outcomes and service together](01-monitoring-signals/README.md#monitor-datadecisionsoutcomes-and-service-together)**
>
> [← Previous · 27.7.1 Test Serving Failure Modes and Edge Deployment](../27-model-deployment-and-serving/07-serving-concerns/01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 28 bottom -->
