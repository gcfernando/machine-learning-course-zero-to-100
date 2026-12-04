<!-- node-id: 17; role: chapter -->
# Responsible AI: fairness, privacy and security

**By the end of this unit, you can identify who can review, correct and communicate a disputed contact decision.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 17.1 | Topic | [Record who is accountable and how decisions can be challenged](01-governance/README.md#record-who-is-accountable-and-how-decisions-can-be-challenged) |
| 17.2 | Topic | [Compare harms using an explicit decision policy](02-fairness/README.md#compare-harms-using-an-explicit-decision-policy) |
| 17.3 | Topic | [State the privacy mechanism and threat model](03-privacy/README.md#state-the-privacy-mechanism-and-threat-model) |
| 17.4 | Topic | [Enforce security at the tool and artifact boundary](04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary) |
| 17.5 | Topic | [Plan abstention, robustness and resource evidence](05-safety/README.md#plan-abstention-robustness-and-resource-evidence) |

[Companion files, figures and worked solutions](../docs/companion-files/17.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A policy specifies an action. Accountability means that someone is assigned to examine that action and can respond when it is disputed. [Revisit 5.1 · Problem Definition](../05-problem-framing-and-data-collection/01-problem-definition/README.md#define-the-decision-before-fitting-a-model).

<!-- unit-reading-map -->

**In this unit**

[1. Responsible AI: fairness, privacy and security](#lesson-17-part-1) · [2. Work it out · Identify who can review, correct and communicate a disputed contact decision](#lesson-17-part-2) · [3. Model and app · What evidence would help someone challenge a contact decision?](#lesson-17-part-3) · [Practice and answers](#lesson-17-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 17 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 1 of 11 in this chapter**
> 📍 Course step 306 of 579 · Current chapter overview 17
>
> **[Next → 17.1 Record who is accountable and how decisions can be challenged](01-governance/README.md#record-who-is-accountable-and-how-decisions-can-be-challenged)**
>
> [← Previous · 16.6.1 Publish a versioned stability report](../16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/01-publish-a-versioned-stability-report.md#publish-a-versioned-stability-report)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 17 top -->

</details>

<a id="lesson-17-part-1"></a>

<p class="lesson-band"><strong>Chapter 17 / Steps 1–3 · Responsible AI: fairness, privacy and security</strong></p>

<a id="lesson-17-step-1"></a>

## 1. Introduction: build intuition

A customer challenges a contact decision. What evidence would let the team reconstruct the decision and review the consequences?

An operator wants to explain a declined contact. Which evidence has to survive the request?

<a id="lesson-17-step-2"></a>

## 2. What it is and why it matters

A policy maps a score to an action. A harm is an adverse consequence of an action or error. To evaluate harm across groups, specify whose decisions are counted and which outcomes are observable.

**Chapter guide and learning sequence**

> [!NOTE]
> How will people be affected, who can review a failure, and what evidence supports deployment? Begin after [evaluation and split boundaries](../09-data-splitting-validation-strategy-and-data-leakage/README.md). These examples use synthetic counts and mock interfaces. The code uses standard Python only.

1. [Governance and recourse](01-governance/README.md)
2. [Fairness and bias](02-fairness/README.md)
3. [Privacy](03-privacy/README.md)
4. [Security boundaries](04-security/README.md)
5. [Safety and robustness](05-safety/README.md)

Ten instructional units include explanations, local diagrams, practical code, separate task solutions and retries. Study estimate is three to five hours. At the checkpoint, write a model-card paragraph with group denominators and missing-label coverage, calculate two fairness rates, identify a privacy mechanism's unit and composition, and reject an unauthorized mock tool request using application policy. Repeat with the fresh cases tomorrow.

[Sources](sources.md) · [Review and scope](review.md) · [Home](../README.md)

[🧪 Train a bounded federated model and account for its release budget](federated-privacy.md)

<a id="lesson-17-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use operational records to review actual decisions. A numerical score alone cannot resolve a complaint or establish fairness.

Review possible harms when predictions influence people or scarce resources. Define the decision and the party who can intervene.

A contact recommendation can affect people.

Threshold selection happens after probability calibration. Changing the cutoff changes the decision rule and its utility, while the saved probability calculation remains the same.

<a id="lesson-17-part-2"></a>

<p class="lesson-band"><strong>Chapter 17 / Steps 4–5 · Work it out · Identify who can review, correct and communicate a disputed contact decision</strong></p>

<a id="lesson-17-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

<a id="lesson-17-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An operator can see “contact” but cannot correct a wrong count. Use this case to identify who can review, correct and communicate a disputed contact decision.

**Worked reasoning.** Name who can recover the original record, judge the correction and tell the caller what happened.

**Work it through on paper.** Keep the decision time, submitted values, model version and decision policy needed to reconstruct the result. A customer’s later outcome alone cannot explain which rule the operator used.

**Manual calculation or check.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

<a id="lesson-17-part-3"></a>

<p class="lesson-band"><strong>Chapter 17 / Steps 6–7 · Model and app · What evidence would help someone challenge a contact decision?</strong></p>

<a id="lesson-17-step-6"></a>

## 6. Show how to apply the concept to a model

Threshold selection happens after probability calibration. Changing the cutoff changes the decision rule and its utility, while the saved probability calculation remains the same.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-17-step-7"></a>

## 7. Show the complete client-application-to-model flow

Document which decision is made, whose outcomes are visible and who can review a disputed record.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="lesson-17-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A contact recommendation can affect people. Document which decision is made, whose outcomes are visible and who can review a disputed record.

**Check your understanding.** What evidence would help someone challenge a contact decision?

**Try it.** The service returns contact = true. Before anyone can challenge that decision, which operational responsibilities must be assigned?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-17)

**You’re ready to continue when you can identify who can review, correct and communicate a disputed contact decision** on the closing exercise and explain how you checked your answer.

**Next unit.** [17.1 · Ethics and Governance](01-governance/README.md#record-who-is-accountable-and-how-decisions-can-be-challenged). There you will separate replaying a disputed score from resolving the caller’s complaint.

<!-- learning-navigation: start 17 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 1 of 11 in this chapter**
> 📍 Course step 306 of 579 · Current chapter overview 17
>
> **[Next → 17.1 Record who is accountable and how decisions can be challenged](01-governance/README.md#record-who-is-accountable-and-how-decisions-can-be-challenged)**
>
> [← Previous · 16.6.1 Publish a versioned stability report](../16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/01-publish-a-versioned-stability-report.md#publish-a-versioned-stability-report)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 17 bottom -->
