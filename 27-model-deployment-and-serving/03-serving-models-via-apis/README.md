<!-- node-id: 27.3; role: topic -->
# Serving Models via APIs

**By the end of this unit, you can predict whether a request matches the pre-call API contract.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [27 Model Deployment and Serving](../README.md#model-deployment-and-serving) → 27.3 Serving Models via APIs

**Build on the parent lesson.** [27 · Model Deployment and Serving](../README.md#model-deployment-and-serving) introduces how to show a useful result or error for the current browser request.

**Before you start.** A client sends a request to a service. The service validates it, prepares the inputs, scores a saved model and returns a response. [Revisit 25.1 · System Design Process](../../25-machine-learning-system-design/01-design-process/README.md#design-the-decision-and-its-interfaces).

<!-- unit-reading-map -->

**In this unit**

[1. Serving Models via APIs](#lesson-27-3-part-1) · [2. Work it out · Predict whether a request matches the pre-call API contract](#lesson-27-3-part-2) · [3. Model and app · Which API behavior should you test after the successful request?](#lesson-27-3-part-3) · [Practice and answers](#lesson-27-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 27.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 5 of 10 in this chapter**
> 📍 Course step 438 of 579 · Current lesson 27.3
>
> **[Next → 27.4 Deployment Platforms](../04-deployment-platforms/README.md#deployment-platforms)**
>
> [← Previous · 27.2 Model Packaging and Serialization](../02-model-packaging-and-serialization/README.md#model-packaging-and-serialization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-3)

<!-- learning-navigation: end 27.3 top -->

</details>

<a id="lesson-27-3-part-1"></a>

<p class="lesson-band"><strong>Topic 27.3 / Steps 1–3 · Serving Models via APIs</strong></p>

<a id="lesson-27-3-step-1"></a>

## 1. Introduction: build intuition

Start with count, channel and schema. Does an incoming request meet the schema?

Use a valid JSON message first, then test a malformed value.

<a id="lesson-27-3-step-2"></a>

## 2. What it is and why it matters

The example service expects a nonnegative whole count. A JSON string that looks numeric does not satisfy the declared type. Reject malformed requests before preprocessing. A production response includes a model version and a recoverable error message.

**In the shared project.** Serving means applying an already fitted model to a new input. The client sends a request to a backend. Their application programming interface, or API, specifies the fields, response and error behavior.

<a id="lesson-27-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use request-time scoring when fresh input matters. Scheduled results may suffice when inputs are stable and the decision need not be immediate.

Validate schema, units and feature types at an API boundary before numerical preprocessing.

<a id="lesson-27-3-part-2"></a>

<p class="lesson-band"><strong>Topic 27.3 / Steps 4–5 · Work it out · Predict whether a request matches the pre-call API contract</strong></p>

<a id="lesson-27-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![quantity = 3 gives True.](../../assets/figures/27-model-deployment-and-serving/03-serving-models-via-apis/figures/27-3.png)

Follow the input into the calculation. A local HTTP client in the capstone tests both successful and rejected requests through the actual endpoint.

<a id="lesson-27-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Start with count, channel and schema. Use this case to predict whether a request matches the pre-call API contract.

**Worked reasoning.** Add a field containing the eventual outcome. The validator should reject that extra field before the scorer receives it.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 27.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>quantity</code> | <code>3</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 27-model-deployment-and-serving/03-serving-models-via-apis/examples/27-3.py`. [Open the script](examples/27-3.py).

```python
quantity = 3
print(type(quantity) is int and quantity>=0)
```

Expected output

```text
True
```

**Authorization.** A request can have valid fields yet come from a caller who cannot use that model. Check the caller's permitted action separately from schema validation and authentication.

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

<a id="lesson-27-3-part-3"></a>

<p class="lesson-band"><strong>Topic 27.3 / Steps 6–7 · Model and app · Which API behavior should you test after the successful request?</strong></p>

<a id="lesson-27-3-step-6"></a>

## 6. Show how to apply the concept to a model

Use a valid JSON message first, then test a malformed value. Follow the returned status before reading a prediction.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-27-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Follow the returned status before reading a prediction.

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

<a id="quiz-27-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `quantity` to `'3'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-3.md) · [Fresh retry](practice/27-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

[Run the real local HTTP and gRPC services and compare permissions and failure responses](../transport-contract.md).

<a id="lesson-27-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use a valid JSON message first, then test a malformed value. Follow the returned status before reading a prediction.

**Check your understanding.** Which API behavior should you test after the successful request?

**Try it.** A client sends the target subscribed_within_7d as an extra field. What should the demo API return?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-27-3)

**You’re ready to continue when you can predict whether a request matches the pre-call API contract** on the closing exercise and explain how you checked your answer.

**Next unit.** [27.4 · Deployment Platforms](../04-deployment-platforms/README.md#deployment-platforms). There you will list the startup guarantees a platform must provide for this model.

<!-- learning-navigation: start 27.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 5 of 10 in this chapter**
> 📍 Course step 438 of 579 · Current lesson 27.3
>
> **[Next → 27.4 Deployment Platforms](../04-deployment-platforms/README.md#deployment-platforms)**
>
> [← Previous · 27.2 Model Packaging and Serialization](../02-model-packaging-and-serialization/README.md#model-packaging-and-serialization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-3)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/03-serving-models-via-apis/figures/27-3.png)

<!-- learning-navigation: end 27.3 bottom -->
