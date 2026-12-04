<!-- node-id: 26.7; role: topic -->
# Governance and Documentation

**By the end of this unit, you can write a release record that distinguishes a policy change from a model change.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [26 MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) → 26.7 Governance and Documentation

**Build on the parent lesson.** [26 · MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) introduces how to identify the artifacts needed to reproduce or roll back a model release.

**Before you start.** A release bundles or identifies the exact software, fitted model and configuration used for serving. A rollback restores a previously approved release. [Revisit 9.4.2 · Prevention](../../09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only).

<!-- unit-reading-map -->

**In this unit**

[1. Governance and Documentation](#lesson-26-7-part-1) · [2. Work it out · Write a release record that distinguishes a policy change from a model change](#lesson-26-7-part-2) · [3. Model and app · Which dataset facts should a reviewer see alongside the model version?](#lesson-26-7-part-3) · [Practice and answers](#lesson-26-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 26.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 11 of 11 in this chapter**
> 📍 Course step 433 of 579 · Current lesson 26.7
>
> **[Next → 27 Model Deployment and Serving](../../27-model-deployment-and-serving/README.md#model-deployment-and-serving)**
>
> [← Previous · 26.6 Containers and Infrastructure](../06-containers-and-infrastructure/README.md#containers-and-infrastructure)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-7)

<!-- learning-navigation: end 26.7 top -->

</details>

<a id="lesson-26-7-part-1"></a>

<p class="lesson-band"><strong>Topic 26.7 / Steps 1–3 · Governance and Documentation</strong></p>

<a id="lesson-26-7-step-1"></a>

## 1. Introduction: build intuition

If only the cutoff moves, record both cutoffs and the policy versions. Can a reviewer trace a decision to an approved release?

Document the synthetic origin, allowed uses and excluded fields.

<a id="lesson-26-7-step-2"></a>

## 2. What it is and why it matters

A governance record associates a request with a model version, data contract and decision timestamp. Retain the minimum fields justified for investigation and define access and retention rules. A model card should describe intended uses, evaluation and known limitations.

**In the shared project.** Machine-learning operations, often called MLOps, covers the repeatable work of training, checking, releasing and maintaining a model. An artifact is a saved output such as the approved parameters.

<a id="lesson-26-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use release controls when a change can affect what callers receive. A successful training run alone does not establish a safe changeover.

Document who approved the data, model and decision policy whenever others will rely on them.

<a id="lesson-26-7-part-2"></a>

<p class="lesson-band"><strong>Topic 26.7 / Steps 4–5 · Work it out · Write a release record that distinguishes a policy change from a model change</strong></p>

<a id="lesson-26-7-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![fields = ['version', 'time'] gives ['schema'].](../../assets/figures/26-mlops-and-machine-learning-engineering/07-governance-and-documentation/figures/26-7.png)

Follow the input into the calculation. Avoid storing raw personal data solely to demonstrate traceability. The local exercises use synthetic inputs.

<a id="lesson-26-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If only the cutoff moves, record both cutoffs and the policy versions. Use this case to write a release record that distinguishes a policy change from a model change.

**Worked reasoning.** The same saved probability can now give a different action.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 26.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>fields</code> | <code>[&#x27;version&#x27;, &#x27;time&#x27;]</code> |
| Terminal · final line | <code>[&#x27;schema&#x27;]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 26-mlops-and-machine-learning-engineering/07-governance-and-documentation/examples/26-7.py`. [Open the script](examples/26-7.py).

```python
fields = ['version', 'time']
print(sorted({'version','time','schema'}-set(fields)))
```

Expected output

```text
['schema']
```

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-26-7-part-3"></a>

<p class="lesson-band"><strong>Topic 26.7 / Steps 6–7 · Model and app · Which dataset facts should a reviewer see alongside the model version?</strong></p>

<a id="lesson-26-7-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Document the synthetic origin, allowed uses and excluded fields. That record helps a reviewer trace a surprising prediction to its assumptions.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-26-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

That record helps a reviewer trace a surprising prediction to its assumptions.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-26-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `fields` to `['version', 'time', 'schema']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-7.md) · [Fresh retry](practice/26-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-26-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Document the synthetic origin, allowed uses and excluded fields. That record helps a reviewer trace a surprising prediction to its assumptions.

**Check your understanding.** Which dataset facts should a reviewer see alongside the model version?

**Try it.** Write a short release record for a model whose input schema stays the same but whose contact threshold changes.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-26-7)

**You’re ready to continue when you can write a release record that distinguishes a policy change from a model change** on the closing exercise and explain how you checked your answer.

**Next unit.** [27 · Model Deployment and Serving](../../27-model-deployment-and-serving/README.md#model-deployment-and-serving). There you will show a useful result or error for the current browser request.

<!-- learning-navigation: start 26.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 11 of 11 in this chapter**
> 📍 Course step 433 of 579 · Current lesson 26.7
>
> **[Next → 27 Model Deployment and Serving](../../27-model-deployment-and-serving/README.md#model-deployment-and-serving)**
>
> [← Previous · 26.6 Containers and Infrastructure](../06-containers-and-infrastructure/README.md#containers-and-infrastructure)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-7)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/07-governance-and-documentation/figures/26-7.png)

<!-- learning-navigation: end 26.7 bottom -->
