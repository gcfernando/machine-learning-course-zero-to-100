<!-- node-id: 26.2; role: topic -->
# Software Engineering for ML

**By the end of this unit, you can write a regression check that detects request-time refitting.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [26 MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) → 26.2 Software Engineering for ML

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 26.2.1 | Section | [Move a Notebook Into Tested Software](01-move-a-notebook-into-tested-software.md#move-a-notebook-into-tested-software) |

**Build on the parent lesson.** [26 · MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) introduces how to identify the artifacts needed to reproduce or roll back a model release.

**Before you start.** A release bundles or identifies the exact software, fitted model and configuration used for serving. A rollback restores a previously approved release. [Revisit 9.4.2 · Prevention](../../09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only).

<!-- unit-reading-map -->

**In this unit**

[1. Software Engineering for ML](#lesson-26-2-part-1) · [2. Work it out · Write a regression check that detects request-time refitting](#lesson-26-2-part-2) · [3. Model and app · Why share a single validator between serving programs?](#lesson-26-2-part-3) · [Practice and answers](#lesson-26-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 26.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 3 of 11 in this chapter**
> 📍 Course step 425 of 579 · Current lesson 26.2
>
> **[Next → 26.2.1 Move a Notebook Into Tested Software](01-move-a-notebook-into-tested-software.md#move-a-notebook-into-tested-software)**
>
> [← Previous · 26.1 MLOps Foundations](../01-mlops-foundations/README.md#mlops-foundations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-2)

<!-- learning-navigation: end 26.2 top -->

</details>

<a id="lesson-26-2-part-1"></a>

<p class="lesson-band"><strong>Topic 26.2 / Steps 1–3 · Software Engineering for ML</strong></p>

<a id="lesson-26-2-step-1"></a>

## 1. Introduction: build intuition

Score a blank input, score several large counts, then score the same blank again. What input contract belongs at the model boundary?

Keep input validation in one scorer used by both backends.

<a id="lesson-26-2-step-2"></a>

## 2. What it is and why it matters

Write validation once and reuse it in a command-line tool, batch job and HTTP handler. This toy count accepts a whole nonnegative number. Reject invalid inputs before transforming them, and preserve a reason the receiving team can act on.

**In the shared project.** Machine-learning operations, often called MLOps, covers the repeatable work of training, checking, releasing and maintaining a model. An artifact is a saved output such as the approved parameters.

<a id="lesson-26-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use release controls when a change can affect what callers receive. A successful training run alone does not establish a safe changeover.

Use tests at numerical, schema and service boundaries when training code becomes a reusable product.

<a id="lesson-26-2-part-2"></a>

<p class="lesson-band"><strong>Topic 26.2 / Steps 4–5 · Work it out · Write a regression check that detects request-time refitting</strong></p>

<a id="lesson-26-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![count = 4 gives True.](../../assets/figures/26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/figures/26-2.png)

Follow the input into the calculation. Python treats Boolean values as a kind of integer in some contexts. The explicit type check enforces the declared schema.

<a id="lesson-26-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Score a blank input, score several large counts, then score the same blank again. Use this case to write a regression check that detects request-time refitting.

**Worked reasoning.** Under frozen preprocessing and a deterministic scorer the two blank results should agree.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 26.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>count</code> | <code>4</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/examples/26-2.py`. [Open the script](examples/26-2.py).

```python
count = 4
print(type(count) is int and count>=0)
```

Expected output

```text
True
```

**Technical debt.** Two copies of the unit conversion can drift apart after a schema upgrade. Centralize the conversion and run a test through both batch and online entry points to avoid contradictory predictions.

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

<a id="lesson-26-2-part-3"></a>

<p class="lesson-band"><strong>Topic 26.2 / Steps 6–7 · Model and app · Why share a single validator between serving programs?</strong></p>

<a id="lesson-26-2-step-6"></a>

## 6. Show how to apply the concept to a model

Keep input validation in one scorer used by both backends. Duplicated validation logic can drift between the notebook and application.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-26-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Duplicated validation logic can drift between the notebook and application.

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

<a id="quiz-26-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `count` to `-1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-2.md) · [Fresh retry](practice/26-2.md). Move on when you can justify your output on a new case.

- [26.2.1 Move a Notebook Into Tested Software](01-move-a-notebook-into-tested-software.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-26-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Keep input validation in one scorer used by both backends. Duplicated validation logic can drift between the notebook and application.

**Check your understanding.** Why share a single validator between serving programs?

**Try it.** What small regression test would catch the service learning a new median from incoming requests?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-26-2)

**You’re ready to continue when you can write a regression check that detects request-time refitting** on the closing exercise and explain how you checked your answer.

**Next unit.** [26.2.1 · Move a Notebook Into Tested Software](01-move-a-notebook-into-tested-software.md#move-a-notebook-into-tested-software). There you will turn a notebook into a repeatable training procedure with a proper split.

<!-- learning-navigation: start 26.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 3 of 11 in this chapter**
> 📍 Course step 425 of 579 · Current lesson 26.2
>
> **[Next → 26.2.1 Move a Notebook Into Tested Software](01-move-a-notebook-into-tested-software.md#move-a-notebook-into-tested-software)**
>
> [← Previous · 26.1 MLOps Foundations](../01-mlops-foundations/README.md#mlops-foundations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-2)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/figures/26-2.png)

<!-- learning-navigation: end 26.2 bottom -->
