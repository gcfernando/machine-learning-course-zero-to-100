<!-- node-id: 10.8.1; role: section -->
# Declare the shape and cost of structured answers

**By the end of this unit, you can specify and evaluate each part of a structured prediction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → [10.8 Multi-Class and Multi-Label Strategies](README.md#choose-whether-labels-can-occur-together) → 10.8.1 Choose a Structured Prediction Formulation

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10.8 · Multi-Class and Multi-Label Strategies](README.md#choose-whether-labels-can-occur-together) introduces how to choose an output representation when more than one label may apply.

**Before you start.** Supervised learning uses input rows with known answers. Regression predicts a number; classification predicts a category or its probability. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Declare the shape and cost of structured answers](#lesson-10-8-1-part-1) · [2. Work it out · Specify and evaluate each part of a structured prediction](#lesson-10-8-1-part-2) · [3. Model and app · What contract changes if one scalar answer becomes several answers?](#lesson-10-8-1-part-3) · [Practice and answers](#lesson-10-8-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.8.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 22 of 23 in this chapter**
> 📍 Course step 205 of 579 · Current lesson 10.8.1
>
> **[Next → 10.9 Choose from evidence and constraints](../09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints)**
>
> [← Previous · 10.8 Choose whether labels can occur together](README.md#choose-whether-labels-can-occur-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-8-1)

<!-- learning-navigation: end 10.8.1 top -->

</details>

<a id="lesson-10-8-1-part-1"></a>

<p class="lesson-band"><strong>Section 10.8.1 / Steps 1–3 · Declare the shape and cost of structured answers</strong></p>

<a id="lesson-10-8-1-step-1"></a>

## 1. Introduction: build intuition

A screen showing two probabilities needs names for both outcomes. What contract changes if one scalar answer becomes several answers?

Adding a vector of responses would require a definition for each entry and changes to both the response and its display.

<a id="lesson-10-8-1-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

An ordinal rating orders classes but does not automatically make adjacent steps equally costly. A hierarchy puts labels under parents and can grade mistakes by their paths. A multi-label vector can contain several positive entries. A multi-output table can mix numerical targets, while a sequence predicts ordered positions. Multi-task learning shares parameters or representations across related tasks and is distinct from merely returning several columns. The structured-output activity below makes those shapes explicit.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-8-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Fit supervised models when reference answers are available. Without outcome labels you can explore patterns but cannot measure supervised prediction error.

Define shape, ordering, validation and error costs when outputs have multiple parts.

<a id="lesson-10-8-1-part-2"></a>

<p class="lesson-band"><strong>Section 10.8.1 / Steps 4–5 · Work it out · Specify and evaluate each part of a structured prediction</strong></p>

<a id="lesson-10-8-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Predicting 4 instead of 5 is one ordered step away. Predicting 1 instead of 5 is four steps away.](../../assets/figures/10-supervised-learning/08-multi-class-and-multi-label-strategies/figures/10.8.1.png)

Read the vertical axis as ordered rating steps under an equal-step assumption. A project cost table can grade those errors differently.

<a id="lesson-10-8-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A screen showing two probabilities needs names for both outcomes. Use this case to specify and evaluate each part of a structured prediction.

**Worked reasoning.** Keep their order, time windows and evaluation measures explicit before comparing models.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.8.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 7 · <code>true_rating</code> | <code>[5, 5]</code> |
| Line 8 · <code>prediction</code> | <code>[4, 1]</code> |
| Line 12 · <code>sequence</code> | <code>[[1, 2, 3]]</code> |
| Terminal · final line | <code>sequence shape (1, 3)</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

This shape exercise uses declared true ratings and example output arrays. It performs no fitting. An ordinal distance requires a stated equal-step convention. Compare the output shape with the target contract before choosing a loss or evaluation metric.

From the course folder run `python 10-supervised-learning/08-multi-class-and-multi-label-strategies/examples/10.8.1.py`. The [complete file](examples/10.8.1.py) also draws the local figure. Its numerical calculation is

```python
import numpy as np
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

true_rating=np.array([5,5])
prediction=np.array([4,1])
distance=np.abs(true_rating-prediction)
multilabel=np.array([[1,0,1],[0,1,1]])
multioutput=np.array([[8.,18.],[10.,20.]])
sequence=np.array([[1,2,3]])
print("rating distances",distance.tolist())
print("multilabel shape",multilabel.shape)
print("multioutput shape",multioutput.shape)
print("sequence shape",sequence.shape)

```

Expected output

```text
rating distances [1, 4]
multilabel shape (2, 3)
multioutput shape (2, 2)
sequence shape (1, 3)
```

The subtraction forms rating errors, and np.abs reports their step distances. A 2 by 3 multi-label matrix means two examples and three binary labels per example. A 2 by 2 numerical target matrix has two numerical outputs per example. A sequence also needs its order and element meaning declared. Shape equality alone cannot establish compatible semantics.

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

<a id="lesson-10-8-1-part-3"></a>

<p class="lesson-band"><strong>Section 10.8.1 / Steps 6–7 · Model and app · What contract changes if one scalar answer becomes several answers?</strong></p>

<a id="lesson-10-8-1-step-6"></a>

## 6. Show how to apply the concept to a model

Adding a vector of responses would require a definition for each entry and changes to both the response and its display.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-8-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Adding a vector of responses would require a definition for each entry and changes to both the response and its display.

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

<a id="quiz-10-8-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Two true ratings are both four. Predictions are three and one. Compute the ordered distances and the mean distance, then explain why a 2 by 3 multi-label output represents a different target contract.

<details><summary><strong>Optional hint</strong></summary>

Subtract predicted ratings from their true ratings and take absolute values. Then name what a row and a column mean.
</details>

[Worked answer](solutions/10.8.1.md) · [Fresh retry](practice/10.8.1.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)

<a id="lesson-10-8-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Adding a vector of responses would require a definition for each entry and changes to both the response and its display.

**Check your understanding.** What contract changes if one scalar answer becomes several answers?

**Try it.** A new service returns two probabilities instead of one. What must its response contract and evaluation specify?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-8-1)

**You’re ready to continue when you can specify and evaluate each part of a structured prediction** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.9 · Algorithm Selection Guide (Classical Supervised Learning)](../09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints). There you will choose between candidate models under accuracy and serving constraints.

<!-- learning-navigation: start 10.8.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 22 of 23 in this chapter**
> 📍 Course step 205 of 579 · Current lesson 10.8.1
>
> **[Next → 10.9 Choose from evidence and constraints](../09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints)**
>
> [← Previous · 10.8 Choose whether labels can occur together](README.md#choose-whether-labels-can-occur-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-8-1)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/08-multi-class-and-multi-label-strategies/figures/10.8.1.png)

<!-- learning-navigation: end 10.8.1 bottom -->
