<!-- node-id: 26.5; role: topic -->
# CI/CD for Machine Learning
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [26 MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) → 26.5 CI/CD for Machine Learning

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 26.5.1 | Section | [Promote, Recover and Reproduce a Model Release](01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release) |

<!-- unit-reading-map -->

**In this unit**

[1. CI/CD for Machine Learning](#lesson-26-5-part-1) · [2. CI/CD for Machine Learning](#lesson-26-5-part-2) · [3. Why are successful API tests insufficient evidence for promotion?](#lesson-26-5-part-3) · [Practice and answers](#lesson-26-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 26.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 8 of 11 in this chapter**
> 📍 Course step 430 of 579 · Current lesson 26.5
>
> **[Next → 26.5.1 Promote, Recover and Reproduce a Model Release](01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release)**
>
> [← Previous · 26.4.1 Evolve a Data Contract Safely](../04-ml-pipelines-and-orchestration/01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-5)

<!-- learning-navigation: end 26.5 top -->

</details>

<a id="lesson-26-5-part-1"></a>

<p class="lesson-band"><strong>Topic 26.5 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-26-5-step-1"></a>

## 1. Introduction: build intuition

What should a continuous-integration job check before promotion?

A release gate can check whether a candidate improves a declared metric. In the worked program, start with <code>checks</code> at <code>[True, False, True]</code>. Follow that value to the result in step 5.

<a id="lesson-26-5-step-2"></a>

## 2. What it is and why it matters

The example requires schema checks, tolerable prediction differences and a working fallback. A passing accuracy score alone cannot verify these properties. Record the test versions and observed failures. Deploy only the immutable candidate evaluated by the release gate.

**In the shared project.** Machine-learning operations, often called MLOps, covers the repeatable work of training, checking, releasing and maintaining a model. An artifact is a saved output such as the approved parameters.

<a id="lesson-26-5-step-3"></a>

## 3. When and where to use it

Run automated checks before promoting a model or preprocessing change into the serving path.

<a id="lesson-26-5-part-2"></a>

<p class="lesson-band"><strong>Topic 26.5 / Steps 4–5 · CI/CD for Machine Learning</strong></p>

<a id="lesson-26-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![checks = [True, False, True] gives hold.](../../assets/figures/26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/figures/26-5.png)

Follow the input into the calculation. Use an environment representative of the intended serving path and label the limits of local tests.

<a id="lesson-26-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 26.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>checks</code> | <code>[True, False, True]</code> |
| Terminal · final line | <code>hold</code> |

**Run the miniature calculation.**

From the course folder run `python 26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/examples/26-5.py`. [Open the script](examples/26-5.py).

```python
checks = [True, False, True]
print('eligible' if all(checks) else 'hold')
```

Expected output

```text
hold
```

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-26-5-part-3"></a>

<p class="lesson-band"><strong>Topic 26.5 / Steps 6–7 · Why are successful API tests insufficient evidence for promotion?</strong></p>

<a id="lesson-26-5-step-6"></a>

## 6. Show how to apply the concept to a model

A release gate can check whether a candidate improves a declared metric. Passing API tests alone cannot establish predictive benefit.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-26-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Passing API tests alone cannot establish predictive benefit.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="quiz-26-5"></a>

## Practical quiz

> [!TIP]
> Change `checks` to `[True, True, True]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-5.md) · [Fresh retry](practice/26-5.md). Move on when you can justify your output on a new case.

- [26.5.1 Promote, Recover and Reproduce a Model Release](01-promote-recover-and-reproduce-a-model-release.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-26-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A release gate can check whether a candidate improves a declared metric. Passing API tests alone cannot establish predictive benefit.

**Check your understanding.** Why are successful API tests insufficient evidence for promotion?

**Try it.** Which checks belong between training a candidate and making it the browser’s default?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-26-5)

**Continue.** [26.5.1 · Promote, Recover and Reproduce a Model Release](01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release). Keep the previous approved artifact and a fixed replay request for recovery checks. Reproducibility includes matching calibration and action.

<!-- learning-navigation: start 26.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 8 of 11 in this chapter**
> 📍 Course step 430 of 579 · Current lesson 26.5
>
> **[Next → 26.5.1 Promote, Recover and Reproduce a Model Release](01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release)**
>
> [← Previous · 26.4.1 Evolve a Data Contract Safely](../04-ml-pipelines-and-orchestration/01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-5)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/figures/26-5.png)

<!-- learning-navigation: end 26.5 bottom -->
