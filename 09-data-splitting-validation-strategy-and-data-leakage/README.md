<!-- node-id: 9; role: chapter -->
# Split data for the question you will answer

**By the end of this unit, you can design a split that tests future calls from previously unseen customers.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 9.1 | Topic | [Give every split a declared job](01-purpose-of-splits/README.md#give-every-split-a-declared-job) |
| 9.2 | Topic | [Create a holdout from the intended population](02-hold-out/README.md#create-a-holdout-from-the-intended-population) |
| 9.3 | Topic | [Rotate development folds while preserving the contract](03-cross-validation/README.md#rotate-development-folds-while-preserving-the-contract) |
| 9.4 | Topic | [Recognize an unfair look at the answer](04-data-leakage/README.md#recognize-an-unfair-look-at-the-answer) |
| 9.5 | Topic | [Evaluate the distribution you intend to serve](05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve) |

[Companion files, figures and worked solutions](../docs/companion-files/09.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Split data for the question you will answer](#lesson-9-part-1) · [2. Work it out · Design a split that tests future calls from previously unseen customers](#lesson-9-part-2) · [3. Model and app · Why are four groups used in the project?](#lesson-9-part-3) · [Practice and answers](#lesson-9-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 1 of 17 in this chapter**
> 📍 Course step 167 of 579 · Current chapter overview 9
>
> **[Next → 9.1 Give every split a declared job](01-purpose-of-splits/README.md#give-every-split-a-declared-job)**
>
> [← Previous · 8.7.1 Trace feature names, unknowns and schema at inference](../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 9 top -->

</details>

<a id="lesson-9-part-1"></a>

<p class="lesson-band"><strong>Chapter 9 / Steps 1–3 · Split data for the question you will answer</strong></p>

<a id="lesson-9-step-1"></a>

## 1. Introduction: build intuition

Two events belong to the same customer. Imagine marking one for practice and the other for an exam intended to measure work on new customers.

A customer has two call records. Could a random row split teach the model something about a supposedly new customer?

<a id="lesson-9-step-2"></a>

## 2. What it is and why it matters

A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

**Chapter guide and learning sequence**

> [!NOTE]
> Will the system predict another independent order, a later event for a known customer, or a future new customer? Set the observation, prediction cutoff, feature availability, group dependence, outcome window and label arrival before inspecting data for modeling choices. Begin after [framing the timeline](../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md).

1. [Give each split its job](01-purpose-of-splits/README.md).
2. [Create a holdout](02-hold-out/README.md).
3. [Use validation that respects structure](03-cross-validation/README.md).
4. [Find and prevent leakage](04-data-leakage/README.md).
5. [Examine distribution limits](05-distribution/README.md).

Sixteen instructional units include distinct worked examples, local diagrams, practical tasks, separate solutions and retries. Study estimate is five to seven hours. CPU scripts need NumPy 2.2.3 and scikit-learn 1.6.1; the shared project uses the pinned review environment.

At the checkpoint, write a split contract for future new customers, assert group/time/label boundaries and show that an extreme evaluation row cannot change a training median. Compare the deliberately invalid leakage demonstration with the valid training-only example. Report raw and population-weighted error on the fixed group fixture. Reattempt the new-customer and median exercises tomorrow with the fresh inputs.

[Pre-call four-cohort project](../projects/pre-call/README.md) · [Sources](sources.md) · [Checks and review](review.md) · [Home](../README.md)

<a id="lesson-9-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Choose a split that reproduces the deployment population and information available at decision time.

Match the split to the intended deployment claim and reserve final outcomes until choices are frozen.

Use four time-ordered, customer-disjoint cohorts. Fit coefficients on the first, calibrate on the second, select the contact cutoff on the third and evaluate once on the fourth.

<a id="lesson-9-part-2"></a>

<p class="lesson-band"><strong>Chapter 9 / Steps 4–5 · Work it out · Design a split that tests future calls from previously unseen customers</strong></p>

<a id="lesson-9-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

<a id="lesson-9-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Put each customer’s two cards together. Use this case to design a split that tests future calls from previously unseen customers.

**Worked reasoning.** To simulate future new customers, place later customer groups after earlier groups and keep each pair on one side of the boundary.

**Work it through on paper.** Yes. Keeping both rows in one group removes this route across the boundary. A separate date check makes sure the training outcomes were available before the later prediction.

**Manual calculation or check.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

<a id="lesson-9-part-3"></a>

<p class="lesson-band"><strong>Chapter 9 / Steps 6–7 · Model and app · Why are four groups used in the project?</strong></p>

<a id="lesson-9-step-6"></a>

## 6. Show how to apply the concept to a model

Use four time-ordered, customer-disjoint cohorts. Fit coefficients on the first, calibrate on the second, select the contact cutoff on the third and evaluate once on the fourth.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-step-7"></a>

## 7. Show the complete client-application-to-model flow

Match the split to the intended deployment claim and reserve final outcomes until choices are frozen.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-9-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Match the split to the intended deployment claim and reserve final outcomes until choices are frozen.

**Check your understanding.** Why are four groups used in the project?

**Try it.** Design a split for predicting calls from later customers when each customer has two rows.

[Check the worked solutions after your attempt](shared-project-answers.md#answer-9)

**You’re ready to continue when you can design a split that tests future calls from previously unseen customers** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.1 · Purpose of Each Split](01-purpose-of-splits/README.md#give-every-split-a-declared-job). There you will assign distinct data groups to fitting, calibration, cutoff choice and final evaluation.

<!-- learning-navigation: start 9 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 1 of 17 in this chapter**
> 📍 Course step 167 of 579 · Current chapter overview 9
>
> **[Next → 9.1 Give every split a declared job](01-purpose-of-splits/README.md#give-every-split-a-declared-job)**
>
> [← Previous · 8.7.1 Trace feature names, unknowns and schema at inference](../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 9 bottom -->
