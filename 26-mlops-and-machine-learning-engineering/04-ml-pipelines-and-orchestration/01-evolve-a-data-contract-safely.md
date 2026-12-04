<!-- node-id: 26.4.1; role: section -->
# Evolve a Data Contract Safely

**By the end of this unit, you can introduce a schema change without silently reinterpreting incoming fields.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [26 MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) → [26.4 ML Pipelines and Orchestration](README.md#ml-pipelines-and-orchestration) → 26.4.1 Evolve a Data Contract Safely

**Build on the parent lesson.** [26.4 · ML Pipelines and Orchestration](README.md#ml-pipelines-and-orchestration) introduces how to trace a candidate through fitting, checking and promotion.

**Before you start.** A release bundles or identifies the exact software, fitted model and configuration used for serving. A rollback restores a previously approved release. [Revisit 9.4.2 · Prevention](../../09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only).

<!-- unit-reading-map -->

**In this unit**

[1. Evolve a Data Contract Safely](#lesson-26-4-1-part-1) · [2. Work it out · Introduce a schema change without silently reinterpreting incoming fields](#lesson-26-4-1-part-2) · [3. Model and app · Would adding a fourth feature be a transparent API change?](#lesson-26-4-1-part-3) · [Practice and answers](#lesson-26-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 26.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 7 of 11 in this chapter**
> 📍 Course step 429 of 579 · Current lesson 26.4.1
>
> **[Next → 26.5 CI/CD for Machine Learning](../05-ci-cd-for-machine-learning/README.md#cicd-for-machine-learning)**
>
> [← Previous · 26.4 ML Pipelines and Orchestration](README.md#ml-pipelines-and-orchestration)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-4-1)

<!-- learning-navigation: end 26.4.1 top -->

</details>

<a id="lesson-26-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 26.4.1 / Steps 1–3 · Evolve a Data Contract Safely</strong></p>

<a id="lesson-26-4-1-step-1"></a>

## 1. Introduction: build intuition

An old client keeps sending the old field name. Does the new unit preserve the old prediction?

A fourth request field currently fails validation.

<a id="lesson-26-4-1-step-2"></a>

## 2. What it is and why it matters

A request with 100 centimetres represents the same physical length as one metre. Convert both schema versions to a canonical value before scoring. Reject unsupported versions explicitly. The operations lab compares predictions and verifies rejection and recovery.

**In the shared project.** Machine-learning operations, often called MLOps, covers the repeatable work of training, checking, releasing and maintaining a model. An artifact is a saved output such as the approved parameters.

<a id="lesson-26-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use release controls when a change can affect what callers receive. A successful training run alone does not establish a safe changeover.

Version incompatible schema changes and test the transition against existing clients.

<a id="lesson-26-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 26.4.1 / Steps 4–5 · Work it out · Introduce a schema change without silently reinterpreting incoming fields</strong></p>

<a id="lesson-26-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![request = ['centimetres-v2', 100] gives 1.0.](../../assets/figures/26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/figures/26-4-1.png)

Follow the input into the calculation. If the numeric values were compared without conversion, the version upgrade would change decisions for the same object.

<a id="lesson-26-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An old client keeps sending the old field name. Use this case to introduce a schema change without silently reinterpreting incoming fields.

**Worked reasoning.** Use an explicit compatible translation or reject the incompatible version clearly before scoring.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 26.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>request</code> | <code>[&#x27;centimetres-v2&#x27;, 100]</code> |
| Line 2 · <code>unit</code> | <code>&#x27;centimetres-v2&#x27;</code> |
| Line 3 · <code>scale</code> | <code>{&#x27;metres-v1&#x27;: 1, &#x27;centimetres-v2&#x27;: 100}</code> |
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/examples/26-4-1.py`. [Open the script](examples/26-4-1.py).

```python
request = ['centimetres-v2', 100]
unit,value=request
scale={'metres-v1':1,'centimetres-v2':100}
print(value/scale[unit] if unit in scale else 'reject')
```

Expected output

```text
1.0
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

<a id="lesson-26-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 26.4.1 / Steps 6–7 · Model and app · Would adding a fourth feature be a transparent API change?</strong></p>

<a id="lesson-26-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

A fourth request field currently fails validation. Introducing it as a new feature would require an explicit contract and model version.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-26-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Introducing it as a new feature would require an explicit contract and model version.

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

<a id="quiz-26-4-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `request` to `['metres-v1', 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-4-1.md) · [Fresh retry](practice/26-4-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-26-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A fourth request field currently fails validation. Introducing it as a new feature would require an explicit contract and model version.

**Check your understanding.** Would adding a fourth feature be a transparent API change?

**Try it.** A future schema renames prior_contacts. What prevents an older client’s valid request from silently changing meaning?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-26-4-1)

**You’re ready to continue when you can introduce a schema change without silently reinterpreting incoming fields** on the closing exercise and explain how you checked your answer.

**Next unit.** [26.5 · CI/CD for Machine Learning](../05-ci-cd-for-machine-learning/README.md#cicd-for-machine-learning). There you will place validation checks between building a candidate and exposing it to callers.

<!-- learning-navigation: start 26.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 7 of 11 in this chapter**
> 📍 Course step 429 of 579 · Current lesson 26.4.1
>
> **[Next → 26.5 CI/CD for Machine Learning](../05-ci-cd-for-machine-learning/README.md#cicd-for-machine-learning)**
>
> [← Previous · 26.4 ML Pipelines and Orchestration](README.md#ml-pipelines-and-orchestration)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-4-1)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/figures/26-4-1.png)

<!-- learning-navigation: end 26.4.1 bottom -->
