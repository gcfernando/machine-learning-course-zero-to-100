<!-- node-id: 30.3.4; role: section -->
# Wine Quality Dataset

**By the end of this unit, you can use the order of a quality rating when measuring prediction errors.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → [30.3 Tabular Regression Datasets](README.md#tabular-regression-datasets) → 30.3.4 Wine Quality Dataset

**Build on the parent lesson.** [30.3 · Tabular Regression Datasets](README.md#tabular-regression-datasets) introduces how to interpret a numerical prediction error in the target’s units.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Wine Quality Dataset](#lesson-30-3-4-part-1) · [2. Work it out · Use the order of a quality rating when measuring prediction errors](#lesson-30-3-4-part-2) · [3. Model and app · What information does an ordered quality rating carry beyond a binary flag?](#lesson-30-3-4-part-3) · [Practice and answers](#lesson-30-3-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 14 of 22 in this chapter**
> 📍 Course step 478 of 579 · Current lesson 30.3.4
>
> **[Next → 30.4 Image Datasets](../04-image-datasets/README.md#image-datasets)**
>
> [← Previous · 30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-3-4)

<!-- learning-navigation: end 30.3.4 top -->

</details>

<a id="lesson-30-3-4-part-1"></a>

<p class="lesson-band"><strong>Section 30.3.4 / Steps 1–3 · Wine Quality Dataset</strong></p>

<a id="lesson-30-3-4-step-1"></a>

## 1. Introduction: build intuition

Missing a rating of five by one level differs from missing it by four. What does a one-point wine quality error mean?

A quality rating has ordered levels.

<a id="lesson-30-3-4-step-2"></a>

## 2. What it is and why it matters

Wine Quality labels are sensory scores on an ordered scale. A prediction of six for a seven-point label is one step away. You can compare regression on the numeric scale with an ordinal classification rule. Discuss whether a larger numerical gap means proportionally larger practical cost.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-3-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Use an ordinal or continuous treatment of a rating only with an explicit interpretation of rating distances.

<a id="lesson-30-3-4-part-2"></a>

<p class="lesson-band"><strong>Section 30.3.4 / Steps 4–5 · Work it out · Use the order of a quality rating when measuring prediction errors</strong></p>

<a id="lesson-30-3-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

One customer contributes a first and a second opportunity. Hiding an outcome for practice must leave it distinct from a recorded zero.

**Miniature example.**

![scores = [6, 7] gives 1 rating steps.](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-4.png)

Follow the input into the calculation. If styles differ by group, preserve style metadata and compare validation errors across them.

<a id="lesson-30-3-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Missing a rating of five by one level differs from missing it by four. Use this case to use the order of a quality rating when measuring prediction errors.

**Worked reasoning.** A distance in rating levels preserves information lost in a simple correct-or-incorrect count.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.3.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>scores</code> | <code>[6, 7]</code> |
| Line 2 · <code>pred</code> | <code>6</code> |
| Line 2 · <code>target</code> | <code>7</code> |
| Terminal · final line | <code>1 rating steps</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/03-tabular-regression-datasets/examples/30-3-4.py`. [Open the script](examples/30-3-4.py).

```python
scores = [6, 7]
pred,target=scores
print(abs(pred-target),'rating steps')
```

Expected output

```text
1 rating steps
```

<details markdown="1"><summary>Shared project comparison · labels</summary>

**Hand check on the call records.** For this constructed experiment reveal the first of each customer's two labels. This leaves 48 visible and 48 hidden labels, with all 96 input rows still present. Fourteen of the visible outcomes are positive.

From the course folder run `python projects/pre-call/course_cases.py labels`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (labels)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `visible_labels` = `48`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    visible = [r for r in train if r["call_id"].endswith("-0")]
    print(len(visible), len(train) - len(visible))
    print(sum(r["subscribed_within_7d"] for r in visible))

</details>

<a id="lesson-30-3-4-part-3"></a>

<p class="lesson-band"><strong>Section 30.3.4 / Steps 6–7 · Model and app · What information does an ordered quality rating carry beyond a binary flag?</strong></p>

<a id="lesson-30-3-4-step-6"></a>

## 6. Show how to apply the concept to a model

A quality rating has ordered levels. The call project's binary event requires only two distinct outcomes and a defined horizon.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-3-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The call project's binary event requires only two distinct outcomes and a defined horizon.

The form accepts predictors only. The actual seven-day outcome is recorded later and cannot be supplied as a substitute for an input.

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

<a id="quiz-30-3-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `scores` to `[4, 7]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-3-4.md) · [Fresh retry](practice/30-3-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-30-3-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A quality rating has ordered levels. The call project's binary event requires only two distinct outcomes and a defined horizon.

**Check your understanding.** What information does an ordered quality rating carry beyond a binary flag?

**Try it.** For an ordered quality rating, when might a difference of two rating levels matter more than a simple wrong-class count?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-3-4)

**You’re ready to continue when you can use the order of a quality rating when measuring prediction errors** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.4 · Image Datasets](../04-image-datasets/README.md#image-datasets). There you will split image examples by original source before augmenting them.

<!-- learning-navigation: start 30.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 14 of 22 in this chapter**
> 📍 Course step 478 of 579 · Current lesson 30.3.4
>
> **[Next → 30.4 Image Datasets](../04-image-datasets/README.md#image-datasets)**
>
> [← Previous · 30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-3-4)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-4.png)

<!-- learning-navigation: end 30.3.4 bottom -->
