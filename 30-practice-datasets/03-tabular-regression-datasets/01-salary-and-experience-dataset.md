<!-- node-id: 30.3.1; role: section -->
# Salary and Experience Dataset

**By the end of this unit, you can put salary measurements on a common time basis before fitting.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → [30.3 Tabular Regression Datasets](README.md#tabular-regression-datasets) → 30.3.1 Salary and Experience Dataset

**Build on the parent lesson.** [30.3 · Tabular Regression Datasets](README.md#tabular-regression-datasets) introduces how to interpret a numerical prediction error in the target’s units.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Salary and Experience Dataset](#lesson-30-3-1-part-1) · [2. Work it out · Put salary measurements on a common time basis before fitting](#lesson-30-3-1-part-2) · [3. Model and app · Why document raw units even when a regressor uses standardized inputs?](#lesson-30-3-1-part-3) · [Practice and answers](#lesson-30-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 11 of 22 in this chapter**
> 📍 Course step 475 of 579 · Current lesson 30.3.1
>
> **[Next → 30.3.2 House Prices Dataset (Ames, Iowa)](02-house-prices-dataset-ames-iowa.md#house-prices-dataset-ames-iowa)**
>
> [← Previous · 30.3 Tabular Regression Datasets](README.md#tabular-regression-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-3-1)

<!-- learning-navigation: end 30.3.1 top -->

</details>

<a id="lesson-30-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 30.3.1 / Steps 1–3 · Salary and Experience Dataset</strong></p>

<a id="lesson-30-3-1-step-1"></a>

## 1. Introduction: build intuition

An illustrative monthly amount of 2,000 becomes 24,000 over twelve months under a constant-payment assumption. How much does one extra year change the predicted salary?

Salary and experience are measured on different axes.

<a id="lesson-30-3-1-step-2"></a>

## 2. What it is and why it matters

Use a fictional salary model of 30 plus 2 per completed year, in thousands of currency units. Derive a prediction by hand and test it. A fitted association between experience and pay does not isolate a causal effect of experience.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Normalize currency and pay periods before comparing salary measurements across records.

<a id="lesson-30-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 30.3.1 / Steps 4–5 · Work it out · Put salary measurements on a common time basis before fitting</strong></p>

<a id="lesson-30-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![years = 3 gives 36 thousands.](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-1.png)

Follow the input into the calculation. Extending this linear rule far beyond the observed years assumes the same relationship continues.

<a id="lesson-30-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An illustrative monthly amount of 2,000 becomes 24,000 over twelve months under a constant-payment assumption. Use this case to put salary measurements on a common time basis before fitting.

**Worked reasoning.** Record currency and period before comparing annual entries.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>years</code> | <code>3</code> |
| Terminal · final line | <code>36 thousands</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/03-tabular-regression-datasets/examples/30-3-1.py`. [Open the script](examples/30-3-1.py).

```python
years = 3
print(30+2*years,'thousands')
```

Expected output

```text
36 thousands
```

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-30-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 30.3.1 / Steps 6–7 · Model and app · Why document raw units even when a regressor uses standardized inputs?</strong></p>

<a id="lesson-30-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Salary and experience are measured on different axes. In the shared model, standardization applies to a contact count and preserves its declared raw unit.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

In the shared model, standardization applies to a contact count and preserves its declared raw unit.

The user enters a whole contact count. The backend performs the saved subtraction and division once. Sending a pre-scaled decimal breaches the raw-input contract.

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

<a id="quiz-30-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `years` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-3-1.md) · [Fresh retry](practice/30-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-30-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Salary and experience are measured on different axes. In the shared model, standardization applies to a contact count and preserves its declared raw unit.

**Check your understanding.** Why document raw units even when a regressor uses standardized inputs?

**Try it.** Two salary records list 50,000, one yearly and one monthly. Can an experience regression combine them directly?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-3-1)

**You’re ready to continue when you can put salary measurements on a common time basis before fitting** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.3.2 · House Prices Dataset (Ames, Iowa)](02-house-prices-dataset-ames-iowa.md#house-prices-dataset-ames-iowa). There you will check when house-price features became available relative to the intended prediction.

<!-- learning-navigation: start 30.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 11 of 22 in this chapter**
> 📍 Course step 475 of 579 · Current lesson 30.3.1
>
> **[Next → 30.3.2 House Prices Dataset (Ames, Iowa)](02-house-prices-dataset-ames-iowa.md#house-prices-dataset-ames-iowa)**
>
> [← Previous · 30.3 Tabular Regression Datasets](README.md#tabular-regression-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-3-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-1.png)

<!-- learning-navigation: end 30.3.1 bottom -->
