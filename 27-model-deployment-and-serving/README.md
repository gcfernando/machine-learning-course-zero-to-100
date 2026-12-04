<!-- node-id: 27; role: chapter -->
# Model Deployment and Serving

**By the end of this unit, you can show a useful result or error for the current browser request.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 27.1 | Topic | [Deployment Patterns](01-deployment-patterns/README.md#deployment-patterns) |
| 27.2 | Topic | [Model Packaging and Serialization](02-model-packaging-and-serialization/README.md#model-packaging-and-serialization) |
| 27.3 | Topic | [Serving Models via APIs](03-serving-models-via-apis/README.md#serving-models-via-apis) |
| 27.4 | Topic | [Deployment Platforms](04-deployment-platforms/README.md#deployment-platforms) |
| 27.5 | Topic | [Model Optimization for Inference](05-model-optimization-for-inference/README.md#model-optimization-for-inference) |
| 27.6 | Topic | [Safe Rollout Strategies](06-safe-rollout-strategies/README.md#safe-rollout-strategies) |
| 27.7 | Topic | [Serving Concerns](07-serving-concerns/README.md#serving-concerns) |

[Companion files, figures and worked solutions](../docs/companion-files/27.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A client sends a request to a service. The service validates it, prepares the inputs, scores a saved model and returns a response. [Revisit 25.1 · System Design Process](../25-machine-learning-system-design/01-design-process/README.md#design-the-decision-and-its-interfaces).

<!-- unit-reading-map -->

**In this unit**

[1. Model Deployment and Serving](#lesson-27-part-1) · [2. Work it out · Show a useful result or error for the current browser request](#lesson-27-part-2) · [3. Model and app · What makes a fitted model usable by the browser?](#lesson-27-part-3) · [Practice and answers](#lesson-27-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 27 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 1 of 10 in this chapter**
> 📍 Course step 434 of 579 · Current chapter overview 27
>
> **[Next → 27.1 Deployment Patterns](01-deployment-patterns/README.md#deployment-patterns)**
>
> [← Previous · 26.7 Governance and Documentation](../26-mlops-and-machine-learning-engineering/07-governance-and-documentation/README.md#governance-and-documentation)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 27 top -->

</details>

<a id="lesson-27-part-1"></a>

<p class="lesson-band"><strong>Chapter 27 / Steps 1–3 · Model Deployment and Serving</strong></p>

<a id="lesson-27-step-1"></a>

## 1. Introduction: build intuition

The training program has finished. Someone using a browser now needs a prediction without running a new training session.

The browser sends an earlier-contact count of −1. At which point should a prediction stop?

<a id="lesson-27-step-2"></a>

## 2. What it is and why it matters

Serving means applying an already fitted model to a new input. The client sends a request to a backend. Their application programming interface, or API, specifies the fields, response and error behavior.

**Chapter guide and learning sequence**

> [!NOTE]
> Start with a frozen artifact, known input schema and a local test client. Follow a request through validation, prediction, monitoring and recovery. Each contract is small enough to test on a CPU.

- [27.1 Deployment Patterns](01-deployment-patterns/README.md)
- [27.1.1 Reconcile a Batch Run and a Safe Retry](01-deployment-patterns/01-reconcile-a-batch-run-and-a-safe-retry.md)
- [27.2 Model Packaging and Serialization](02-model-packaging-and-serialization/README.md)
- [27.3 Serving Models via APIs](03-serving-models-via-apis/README.md)
- [27.4 Deployment Platforms](04-deployment-platforms/README.md)
- [27.5 Model Optimization for Inference](05-model-optimization-for-inference/README.md)
- [27.6 Safe Rollout Strategies](06-safe-rollout-strategies/README.md)
- [27.7 Serving Concerns](07-serving-concerns/README.md)
- [27.7.1 Test Serving Failure Modes and Edge Deployment](07-serving-concerns/01-test-serving-failure-modes-and-edge-deployment.md)

[Run real loopback requests](../projects/pre-call/serving.md) and [reconcile retries and labels](../projects/operations/README.md). Live cloud, edge hardware and distributed load tests remain optional and unverified.

## Sources and review

scikit-learn developers, [model persistence](https://scikit-learn.org/stable/model_persistence.html), read 2026-12-03. The runnable service uses the original project's numeric JSON artifact.

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

<a id="lesson-27-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use request-time scoring when fresh input matters. Scheduled results may suffice when inputs are stable and the decision need not be immediate.

Choose a serving pattern only after specifying valid inputs, response deadlines and failure behavior.

A fitted rule becomes usable when another program can send a valid request and understand the result or error.

Run input checks ahead of the stored imputer and encoder. Reject impossible values before they can be given a plausible-looking probability.

<a id="lesson-27-part-2"></a>

<p class="lesson-band"><strong>Chapter 27 / Steps 4–5 · Work it out · Show a useful result or error for the current browser request</strong></p>

<a id="lesson-27-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

<a id="lesson-27-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose the first request succeeds and the next loses its connection. Use this case to show a useful result or error for the current browser request.

**Worked reasoning.** Clear the first result and display the second request’s failure so the old estimate cannot be mistaken for a new one.

**Work it through on paper.** The count violates the contract before preprocessing. Validation returns an error. For a valid count the service instead reuses the fitted representation, scores it and returns the model version with the estimate.

**Manual calculation or check.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

<a id="lesson-27-part-3"></a>

<p class="lesson-band"><strong>Chapter 27 / Steps 6–7 · Model and app · What makes a fitted model usable by the browser?</strong></p>

<a id="lesson-27-step-6"></a>

## 6. Show how to apply the concept to a model

Run input checks ahead of the stored imputer and encoder. Reject impossible values before they can be given a plausible-looking probability.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-27-step-7"></a>

## 7. Show the complete client-application-to-model flow

A fitted rule becomes usable when another program can send a valid request and understand the result or error.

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

<a id="lesson-27-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A fitted rule becomes usable when another program can send a valid request and understand the result or error.

**Check your understanding.** What makes a fitted model usable by the browser?

**Try it.** Which failure should the pre-call client show if the server is unreachable immediately after a successful prediction?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-27)

**You’re ready to continue when you can show a useful result or error for the current browser request** on the closing exercise and explain how you checked your answer.

**Next unit.** [27.1 · Deployment Patterns](01-deployment-patterns/README.md#deployment-patterns). There you will choose between scheduled batch scores and a request-time prediction.

<!-- learning-navigation: start 27 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 1 of 10 in this chapter**
> 📍 Course step 434 of 579 · Current chapter overview 27
>
> **[Next → 27.1 Deployment Patterns](01-deployment-patterns/README.md#deployment-patterns)**
>
> [← Previous · 26.7 Governance and Documentation](../26-mlops-and-machine-learning-engineering/07-governance-and-documentation/README.md#governance-and-documentation)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 27 bottom -->
