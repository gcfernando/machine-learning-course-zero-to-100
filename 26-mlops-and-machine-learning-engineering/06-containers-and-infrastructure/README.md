<!-- node-id: 26.6; role: topic -->
# Containers and Infrastructure

**By the end of this unit, you can recognize an incomplete serving environment at startup.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [26 MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) → 26.6 Containers and Infrastructure

**Build on the parent lesson.** [26 · MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) introduces how to identify the artifacts needed to reproduce or roll back a model release.

**Before you start.** A release bundles or identifies the exact software, fitted model and configuration used for serving. A rollback restores a previously approved release. [Revisit 9.4.2 · Prevention](../../09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only).

<!-- unit-reading-map -->

**In this unit**

[1. Containers and Infrastructure](#lesson-26-6-part-1) · [2. Work it out · Recognize an incomplete serving environment at startup](#lesson-26-6-part-2) · [3. Model and app · Does packaging the app in a container measure throughput?](#lesson-26-6-part-3) · [Practice and answers](#lesson-26-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 26.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 10 of 11 in this chapter**
> 📍 Course step 432 of 579 · Current lesson 26.6
>
> **[Next → 26.7 Governance and Documentation](../07-governance-and-documentation/README.md#governance-and-documentation)**
>
> [← Previous · 26.5.1 Promote, Recover and Reproduce a Model Release](../05-ci-cd-for-machine-learning/01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-6)

<!-- learning-navigation: end 26.6 top -->

</details>

<a id="lesson-26-6-part-1"></a>

<p class="lesson-band"><strong>Topic 26.6 / Steps 1–3 · Containers and Infrastructure</strong></p>

<a id="lesson-26-6-step-1"></a>

## 1. Introduction: build intuition

Code without the required approved model cannot produce a trustworthy estimate. Will a packaged worker fit its memory budget?

Packaging a service in a container does not establish its throughput.

<a id="lesson-26-6-step-2"></a>

## 2. What it is and why it matters

A packaged runtime needs room for library code, model weights and working arrays. Add them before comparing with the deployment limit. Containerization packages dependencies, while the host still supplies resources and the kernel. Use the same entry point for the smoke test and normal scoring.

**In the shared project.** Machine-learning operations, often called MLOps, covers the repeatable work of training, checking, releasing and maintaining a model. An artifact is a saved output such as the approved parameters.

<a id="lesson-26-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use release controls when a change can affect what callers receive. A successful training run alone does not establish a safe changeover.

Package and verify runtime dependencies and artifacts on the infrastructure that will actually serve them.

<a id="lesson-26-6-part-2"></a>

<p class="lesson-band"><strong>Topic 26.6 / Steps 4–5 · Work it out · Recognize an incomplete serving environment at startup</strong></p>

<a id="lesson-26-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Repeated inputs make an easy ordering check. The first two calls are phone, the next two email.

**Miniature example.**

![budget = 500 gives True.](../../assets/figures/26-mlops-and-machine-learning-engineering/06-containers-and-infrastructure/figures/26-6.png)

Follow the input into the calculation. This arithmetic checks a planning assumption. Measure peak resident memory and actual request load on the target environment.

<a id="lesson-26-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Code without the required approved model cannot produce a trustworthy estimate. Use this case to recognize an incomplete serving environment at startup.

**Worked reasoning.** A startup check should report the missing artifact before the service claims readiness.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 26.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>budget</code> | <code>500</code> |
| Line 2 · <code>weights</code> | <code>200</code> |
| Line 2 · <code>buffers</code> | <code>120</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 26-mlops-and-machine-learning-engineering/06-containers-and-infrastructure/examples/26-6.py`. [Open the script](examples/26-6.py).

```python
budget = 500
weights,runtime,buffers=200,180,120
print(weights+runtime+buffers<=budget)
```

Expected output

```text
True
```

<details markdown="1"><summary>Shared project comparison · batch</summary>

**Hand check on the call records.** Score the four inputs in order. Then form two chunks of two, score each and concatenate their results in the original order. Both runs yield approximately 0.294899, 0.294899, 0.330067 and 0.330067.

From the course folder run `python projects/pre-call/course_cases.py batch`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (batch)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_ordered_outputs` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    batch = run(["batch"])["batch"]
    print(batch["records"], batch["batches"], batch["same_ordered_outputs"])
    print(batch["probabilities"])

</details>

<a id="lesson-26-6-part-3"></a>

<p class="lesson-band"><strong>Topic 26.6 / Steps 6–7 · Model and app · Does packaging the app in a container measure throughput?</strong></p>

<a id="lesson-26-6-step-6"></a>

## 6. Show how to apply the concept to a model

Packaging a service in a container does not establish its throughput. Measure ordering and latency under the actual runner.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-26-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Measure ordering and latency under the actual runner.

The form exposes a single-request endpoint. The offline chunk experiment passes each request through the same scorer and keeps its result in event order.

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

<a id="quiz-26-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `budget` to `600`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-6.md) · [Fresh retry](practice/26-6.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-26-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Packaging a service in a container does not establish its throughput. Measure ordering and latency under the actual runner.

**Check your understanding.** Does packaging the app in a container measure throughput?

**Try it.** If a container has the right application code but omits the model artifact, what should its startup report?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-26-6)

**You’re ready to continue when you can recognize an incomplete serving environment at startup** on the closing exercise and explain how you checked your answer.

**Next unit.** [26.7 · Governance and Documentation](../07-governance-and-documentation/README.md#governance-and-documentation). There you will write a release record that distinguishes a policy change from a model change.

<!-- learning-navigation: start 26.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 10 of 11 in this chapter**
> 📍 Course step 432 of 579 · Current lesson 26.6
>
> **[Next → 26.7 Governance and Documentation](../07-governance-and-documentation/README.md#governance-and-documentation)**
>
> [← Previous · 26.5.1 Promote, Recover and Reproduce a Model Release](../05-ci-cd-for-machine-learning/01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-6)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/06-containers-and-infrastructure/figures/26-6.png)

<!-- learning-navigation: end 26.6 bottom -->
