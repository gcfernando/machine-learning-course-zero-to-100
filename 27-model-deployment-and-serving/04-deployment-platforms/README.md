<!-- node-id: 27.4; role: topic -->
# Deployment Platforms

**By the end of this unit, you can list the startup guarantees a platform must provide for this model.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [27 Model Deployment and Serving](../README.md#model-deployment-and-serving) → 27.4 Deployment Platforms

**Build on the parent lesson.** [27 · Model Deployment and Serving](../README.md#model-deployment-and-serving) introduces how to show a useful result or error for the current browser request.

**Before you start.** A client sends a request to a service. The service validates it, prepares the inputs, scores a saved model and returns a response. [Revisit 25.1 · System Design Process](../../25-machine-learning-system-design/01-design-process/README.md#design-the-decision-and-its-interfaces).

<!-- unit-reading-map -->

**In this unit**

[1. Deployment Platforms](#lesson-27-4-part-1) · [2. Work it out · List the startup guarantees a platform must provide for this model](#lesson-27-4-part-2) · [3. Model and app · What needs checking beyond local success before hosting the service for others?](#lesson-27-4-part-3) · [Practice and answers](#lesson-27-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 27.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 6 of 10 in this chapter**
> 📍 Course step 439 of 579 · Current lesson 27.4
>
> **[Next → 27.5 Model Optimization for Inference](../05-model-optimization-for-inference/README.md#model-optimization-for-inference)**
>
> [← Previous · 27.3 Serving Models via APIs](../03-serving-models-via-apis/README.md#serving-models-via-apis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-4)

<!-- learning-navigation: end 27.4 top -->

</details>

<a id="lesson-27-4-part-1"></a>

<p class="lesson-band"><strong>Topic 27.4 / Steps 1–3 · Deployment Platforms</strong></p>

<a id="lesson-27-4-step-1"></a>

## 1. Introduction: build intuition

The service needs access to a compatible runtime, the approved model bytes and the expected schema. Which platform meets the throughput requirement?

Selecting a hosting platform also sets requirements for startup failure, authentication and service availability.

<a id="lesson-27-4-step-2"></a>

## 2. What it is and why it matters

A host serves two requests per second per worker in a small benchmark. At three workers the simplified capacity bound is six requests per second. Compare this with required load, memory and availability. Queuing and shared hardware can reduce real capacity.

**In the shared project.** Serving means applying an already fitted model to a new input. The client sends a request to a backend. Their application programming interface, or API, specifies the fields, response and error behavior.

<a id="lesson-27-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use request-time scoring when fresh input matters. Scheduled results may suffice when inputs are stable and the decision need not be immediate.

Compare serving platforms against measured workload, artifact integrity and operational requirements.

<a id="lesson-27-4-part-2"></a>

<p class="lesson-band"><strong>Topic 27.4 / Steps 4–5 · Work it out · List the startup guarantees a platform must provide for this model</strong></p>

<a id="lesson-27-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![workers = 3 gives 6 requests/s.](../../assets/figures/27-model-deployment-and-serving/04-deployment-platforms/figures/27-4.png)

Follow the input into the calculation. This is an idealized planning calculation. Run a load test on the intended platform before relying on it.

<a id="lesson-27-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** The service needs access to a compatible runtime, the approved model bytes and the expected schema. Use this case to list the startup guarantees a platform must provide for this model.

**Worked reasoning.** Check those before routing a real request to it.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 27.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>workers</code> | <code>3</code> |
| Terminal · final line | <code>6 requests/s</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 27-model-deployment-and-serving/04-deployment-platforms/examples/27-4.py`. [Open the script](examples/27-4.py).

```python
workers = 3
print(2*workers,'requests/s')
```

Expected output

```text
6 requests/s
```

<details markdown="1"><summary>Shared project comparison · schema</summary>

**Hand check on the call records.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

</details>

<a id="lesson-27-4-part-3"></a>

<p class="lesson-band"><strong>Topic 27.4 / Steps 6–7 · Model and app · What needs checking beyond local success before hosting the service for others?</strong></p>

<a id="lesson-27-4-step-6"></a>

## 6. Show how to apply the concept to a model

Selecting a hosting platform also sets requirements for startup failure, authentication and service availability. Local success verifies only the demo.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-27-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Local success verifies only the demo.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-27-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `workers` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-4.md) · [Fresh retry](practice/27-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-27-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Selecting a hosting platform also sets requirements for startup failure, authentication and service availability. Local success verifies only the demo.

**Check your understanding.** What needs checking beyond local success before hosting the service for others?

**Try it.** What capabilities would a serving platform need to reproduce the learning demo’s model startup checks?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-27-4)

**You’re ready to continue when you can list the startup guarantees a platform must provide for this model** on the closing exercise and explain how you checked your answer.

**Next unit.** [27.5 · Model Optimization for Inference](../05-model-optimization-for-inference/README.md#model-optimization-for-inference). There you will evaluate the practical trade-offs of a compressed model.

<!-- learning-navigation: start 27.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 6 of 10 in this chapter**
> 📍 Course step 439 of 579 · Current lesson 27.4
>
> **[Next → 27.5 Model Optimization for Inference](../05-model-optimization-for-inference/README.md#model-optimization-for-inference)**
>
> [← Previous · 27.3 Serving Models via APIs](../03-serving-models-via-apis/README.md#serving-models-via-apis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-4)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/04-deployment-platforms/figures/27-4.png)

<!-- learning-navigation: end 27.4 bottom -->
