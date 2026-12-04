<!-- node-id: 26.5.1; role: section -->
# Promote, Recover and Reproduce a Model Release
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [26 MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) → [26.5 CI/CD for Machine Learning](README.md#cicd-for-machine-learning) → 26.5.1 Promote, Recover and Reproduce a Model Release

<!-- unit-reading-map -->

**In this unit**

[1. Promote, Recover and Reproduce a Model Release](#lesson-26-5-1-part-1) · [2. Promote, Recover and Reproduce a Model Release](#lesson-26-5-1-part-2) · [3. What evidence allows a previous serving version to be recovered and checked?](#lesson-26-5-1-part-3) · [Practice and answers](#lesson-26-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 26.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 9 of 11 in this chapter**
> 📍 Course step 431 of 579 · Current lesson 26.5.1
>
> **[Next → 26.6 Containers and Infrastructure](../06-containers-and-infrastructure/README.md#containers-and-infrastructure)**
>
> [← Previous · 26.5 CI/CD for Machine Learning](README.md#cicd-for-machine-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-5-1)

<!-- learning-navigation: end 26.5.1 top -->

</details>

<a id="lesson-26-5-1-part-1"></a>

<p class="lesson-band"><strong>Section 26.5.1 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-26-5-1-step-1"></a>

## 1. Introduction: build intuition

Which model version serves after a rejected upgrade?

Keep the previous approved artifact and a fixed replay request for recovery checks. In the worked program, start with <code>approved</code> at <code>False</code>. Follow that value to the result in step 5.

<a id="lesson-26-5-1-step-2"></a>

## 2. What it is and why it matters

Keep the approved artifact active until the candidate passes validation. A failed load should leave the serving pointer and known-good responses intact. Exercise a fresh request after rejection. A verified rollback identifies the exact artifact and confirms output parity.

**In the shared project.** Machine-learning operations, often called MLOps, covers the repeatable work of training, checking, releasing and maintaining a model. An artifact is a saved output such as the approved parameters.

<a id="lesson-26-5-1-step-3"></a>

## 3. When and where to use it

Use an approved rollback target and replay check when a new release breaks a previously valid request.

<a id="lesson-26-5-1-part-2"></a>

<p class="lesson-band"><strong>Section 26.5.1 / Steps 4–5 · Promote, Recover and Reproduce a Model Release</strong></p>

<a id="lesson-26-5-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![approved = False gives model-1.](../../assets/figures/26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/figures/26-5-1.png)

Follow the input into the calculation. The pre-call HTTP check exercises an actual digest mismatch and an incompatible candidate, then reloads the approved bytes.

<a id="lesson-26-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 26.5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>approved</code> | <code>False</code> |
| Line 2 · <code>active</code> | <code>&#x27;model-1&#x27;</code> |
| Terminal · final line | <code>model-1</code> |

**Run the miniature calculation.**

From the course folder run `python 26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/examples/26-5-1.py`. [Open the script](examples/26-5-1.py).

```python
approved = False
active='model-1'
if approved:
    active='model-2'
print(active)
```

Expected output

```text
model-1
```

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-26-5-1-part-3"></a>

<p class="lesson-band"><strong>Section 26.5.1 / Steps 6–7 · What evidence allows a previous serving version to be recovered and checked?</strong></p>

<a id="lesson-26-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

Keep the previous approved artifact and a fixed replay request for recovery checks. Reproducibility includes matching calibration and action.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-26-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Reproducibility includes matching calibration and action.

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

<a id="quiz-26-5-1"></a>

## Practical quiz

> [!TIP]
> Change `approved` to `True`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-5-1.md) · [Fresh retry](practice/26-5-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-26-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Keep the previous approved artifact and a fixed replay request for recovery checks. Reproducibility includes matching calibration and action.

**Check your understanding.** What evidence allows a previous serving version to be recovered and checked?

**Try it.** A newly promoted service fails a known valid request. How would you verify recovery after rollback?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-26-5-1)

**Continue.** [26.6 · Containers and Infrastructure](../06-containers-and-infrastructure/README.md#containers-and-infrastructure). Packaging a service in a container does not establish its throughput. Measure ordering and latency under the actual runner.

<!-- learning-navigation: start 26.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 9 of 11 in this chapter**
> 📍 Course step 431 of 579 · Current lesson 26.5.1
>
> **[Next → 26.6 Containers and Infrastructure](../06-containers-and-infrastructure/README.md#containers-and-infrastructure)**
>
> [← Previous · 26.5 CI/CD for Machine Learning](README.md#cicd-for-machine-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-5-1)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/figures/26-5-1.png)

<!-- learning-navigation: end 26.5.1 bottom -->
