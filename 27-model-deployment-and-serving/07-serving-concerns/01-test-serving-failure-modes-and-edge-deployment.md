<!-- node-id: 27.7.1; role: section -->
# Test Serving Failure Modes and Edge Deployment

**By the end of this unit, you can choose an explicit failure response when no trusted scorer is available.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [27 Model Deployment and Serving](../README.md#model-deployment-and-serving) → [27.7 Serving Concerns](README.md#serving-concerns) → 27.7.1 Test Serving Failure Modes and Edge Deployment

**Build on the parent lesson.** [27.7 · Serving Concerns](README.md#serving-concerns) introduces how to reason about concurrent requests with frozen preprocessing.

**Before you start.** A client sends a request to a service. The service validates it, prepares the inputs, scores a saved model and returns a response. [Revisit 25.1 · System Design Process](../../25-machine-learning-system-design/01-design-process/README.md#design-the-decision-and-its-interfaces).

<!-- unit-reading-map -->

**In this unit**

[1. Test Serving Failure Modes and Edge Deployment](#lesson-27-7-1-part-1) · [2. Work it out · Choose an explicit failure response when no trusted scorer is available](#lesson-27-7-1-part-2) · [3. Model and app · What should the interface display after a server or artifact failure?](#lesson-27-7-1-part-3) · [Practice and answers](#lesson-27-7-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 27.7.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 10 of 10 in this chapter**
> 📍 Course step 443 of 579 · Current lesson 27.7.1
>
> **[Next → 28 Monitoring and maintenance](../../28-monitoring-and-maintenance/README.md#monitoring-and-maintenance)**
>
> [← Previous · 27.7 Serving Concerns](README.md#serving-concerns)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-7-1)

<!-- learning-navigation: end 27.7.1 top -->

</details>

<a id="lesson-27-7-1-part-1"></a>

<p class="lesson-band"><strong>Section 27.7.1 / Steps 1–3 · Test Serving Failure Modes and Edge Deployment</strong></p>

<a id="lesson-27-7-1-step-1"></a>

## 1. Introduction: build intuition

If the network is down and local model verification fails, the service lacks an approved scoring path. Can an edge device load this model?

Simulate an invalid artifact or missing backend and check the client's error state.

<a id="lesson-27-7-1-step-2"></a>

## 2. What it is and why it matters

A device reserves 16 MiB for the runtime out of 64 MiB total. The model and its buffers must fit in the remaining 48. A successful desktop prediction cannot establish edge feasibility. Test cold load, malformed inputs and numerical parity on the target device.

**In the shared project.** Serving means applying an already fitted model to a new input. The client sends a request to a backend. Their application programming interface, or API, specifies the fields, response and error behavior.

<a id="lesson-27-7-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use request-time scoring when fresh input matters. Scheduled results may suffice when inputs are stable and the decision need not be immediate.

Test network loss, corruption and unavailable dependencies before relying on an edge fallback.

<a id="lesson-27-7-1-part-2"></a>

<p class="lesson-band"><strong>Section 27.7.1 / Steps 4–5 · Work it out · Choose an explicit failure response when no trusted scorer is available</strong></p>

<a id="lesson-27-7-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![model_mib = 48 gives True.](../../assets/figures/27-model-deployment-and-serving/07-serving-concerns/figures/27-7-1.png)

Follow the input into the calculation. This fixture tests a memory contract. It does not claim measurement on edge hardware.

<a id="lesson-27-7-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the network is down and local model verification fails, the service lacks an approved scoring path. Use this case to choose an explicit failure response when no trusted scorer is available.

**Worked reasoning.** Show the failure rather than reusing an unrelated old result.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 27.7.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>model_mib</code> | <code>48</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 27-model-deployment-and-serving/07-serving-concerns/examples/27-7-1.py`. [Open the script](examples/27-7-1.py).

```python
model_mib = 48
print(model_mib+16<=64)
```

Expected output

```text
True
```

**TinyML.** On a device with 64 KiB of available RAM, 40 KiB of weights and 30 KiB of working buffers do not fit together. Measure peak usage, including activations and runtime buffers, on a representative device.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-27-7-1-part-3"></a>

<p class="lesson-band"><strong>Section 27.7.1 / Steps 6–7 · Model and app · What should the interface display after a server or artifact failure?</strong></p>

<a id="lesson-27-7-1-step-6"></a>

## 6. Show how to apply the concept to a model

Simulate an invalid artifact or missing backend and check the client's error state. A stale percentage must not look like a new estimate.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-27-7-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A stale percentage must not look like a new estimate.

The service verifies the saved model at startup. The version in a successful response identifies the approved artifact used for this request.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-27-7-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `model_mib` to `49`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-7-1.md) · [Fresh retry](practice/27-7-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-27-7-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Simulate an invalid artifact or missing backend and check the client's error state. A stale percentage must not look like a new estimate.

**Check your understanding.** What should the interface display after a server or artifact failure?

**Try it.** A device loses connectivity and has a cached model with the wrong fingerprint. Is returning a local score an acceptable fallback?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-27-7-1)

**You’re ready to continue when you can choose an explicit failure response when no trusted scorer is available** on the closing exercise and explain how you checked your answer.

**Next unit.** [28 · Monitoring and Maintenance](../../28-monitoring-and-maintenance/README.md#monitoring-and-maintenance). There you will separate immediately observable service signals from outcomes that arrive later.

<!-- learning-navigation: start 27.7.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 10 of 10 in this chapter**
> 📍 Course step 443 of 579 · Current lesson 27.7.1
>
> **[Next → 28 Monitoring and maintenance](../../28-monitoring-and-maintenance/README.md#monitoring-and-maintenance)**
>
> [← Previous · 27.7 Serving Concerns](README.md#serving-concerns)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-7-1)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/07-serving-concerns/figures/27-7-1.png)

<!-- learning-navigation: end 27.7.1 bottom -->
