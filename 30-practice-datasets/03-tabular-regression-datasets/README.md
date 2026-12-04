<!-- node-id: 30.3; role: topic -->
# Tabular Regression Datasets

**By the end of this unit, you can interpret a numerical prediction error in the target’s units.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → 30.3 Tabular Regression Datasets

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 30.3.1 | Section | [Salary and Experience Dataset](01-salary-and-experience-dataset.md#salary-and-experience-dataset) |
| 30.3.2 | Section | [House Prices Dataset (Ames, Iowa)](02-house-prices-dataset-ames-iowa.md#house-prices-dataset-ames-iowa) |
| 30.3.3 | Section | [Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing) |
| 30.3.4 | Section | [Wine Quality Dataset](04-wine-quality-dataset.md#wine-quality-dataset) |

**Build on the parent lesson.** [30 · Practice Datasets](../README.md#practice-datasets) introduces how to check whether a second dataset supports the same prediction question.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Tabular Regression Datasets](#lesson-30-3-part-1) · [2. Work it out · Interpret a numerical prediction error in the target’s units](#lesson-30-3-part-2) · [3. Model and app · What units would you expect from a continuous response versus a probability error?](#lesson-30-3-part-3) · [Practice and answers](#lesson-30-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 10 of 22 in this chapter**
> 📍 Course step 474 of 579 · Current lesson 30.3
>
> **[Next → 30.3.1 Salary and Experience Dataset](01-salary-and-experience-dataset.md#salary-and-experience-dataset)**
>
> [← Previous · 30.2.5 Iris Dataset](../02-tabular-classification-datasets/05-iris-dataset.md#iris-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-3)

<!-- learning-navigation: end 30.3 top -->

</details>

<a id="lesson-30-3-part-1"></a>

<p class="lesson-band"><strong>Topic 30.3 / Steps 1–3 · Tabular Regression Datasets</strong></p>

<a id="lesson-30-3-step-1"></a>

## 1. Introduction: build intuition

An absolute error of five could mean minutes or euros. How far off is a continuous prediction?

A continuous response has units and a range.

<a id="lesson-30-3-step-2"></a>

## 2. What it is and why it matters

Regression predicts a numeric quantity. For a small synthetic price table calculate average absolute error in the original currency units. Predicting a log-transformed target requires converting predictions back before reporting currency error.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Choose regression when the requested target is a numerical measurement with meaningful units.

<a id="lesson-30-3-part-2"></a>

<p class="lesson-band"><strong>Topic 30.3 / Steps 4–5 · Work it out · Interpret a numerical prediction error in the target’s units</strong></p>

<a id="lesson-30-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The four labels include two zeros and two ones. A shared probability guess incurs different errors on those outcomes.

![Four outcomes trace the error as the constant probability changes](../../assets/figures/pre-call/four-call-loss.png)

*Four outcomes trace the error as the constant probability changes.*

**Miniature example.**

![errors = [-2, 4] gives 3.0.](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3.png)

Follow the input into the calculation. Report test size, units and a simple baseline. Equal mean errors can hide very different tail losses.

<a id="lesson-30-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An absolute error of five could mean minutes or euros. Use this case to interpret a numerical prediction error in the target’s units.

**Worked reasoning.** Read the target definition before interpreting the size of that error.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>errors</code> | <code>[-2, 4]</code> |
| Terminal · final line | <code>3.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/03-tabular-regression-datasets/examples/30-3.py`. [Open the script](examples/30-3.py).

```python
errors = [-2, 4]
print(sum(abs(e) for e in errors)/len(errors))
```

Expected output

```text
3.0
```

<details markdown="1"><summary>Shared project comparison · loss</summary>

**Hand check on the call records.** Start at 0.25. For the two ones the squared error is 0.5625 each; for the zeros it is 0.0625 each. The mean is 0.3125. A step of 0.25 against slope −0.5 raises the guess to 0.375 and lowers the mean to 0.265625.

From the course folder run `python projects/pre-call/course_cases.py loss`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (loss)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `after` = `0.265625`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [r["subscribed_within_7d"] for r in train[:4]]
    for guess in (0.25, 0.375, 0.5):
        error = sum((guess - flag) ** 2 for flag in flags) / len(flags)
        print(guess, error)

</details>

<a id="lesson-30-3-part-3"></a>

<p class="lesson-band"><strong>Topic 30.3 / Steps 6–7 · Model and app · What units would you expect from a continuous response versus a probability error?</strong></p>

<a id="lesson-30-3-step-6"></a>

## 6. Show how to apply the concept to a model

A continuous response has units and a range. A binary subscription outcome instead makes squared error a measure of probability accuracy.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A binary subscription outcome instead makes squared error a measure of probability accuracy.

Training updates happen offline. Pressing the prediction button computes a forward score with fixed parameters and does not compute a new gradient.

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

<a id="quiz-30-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `errors` to `[-1, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-3.md) · [Fresh retry](practice/30-3.md). Move on when you can justify your output on a new case.

- [30.3.1 Salary and Experience Dataset](01-salary-and-experience-dataset.md)
- [30.3.2 House Prices Dataset (Ames, Iowa)](02-house-prices-dataset-ames-iowa.md)
- [30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md)
- [30.3.4 Wine Quality Dataset](04-wine-quality-dataset.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-30-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A continuous response has units and a range. A binary subscription outcome instead makes squared error a measure of probability accuracy.

**Check your understanding.** What units would you expect from a continuous response versus a probability error?

**Try it.** In a regression practice file, why record the target’s unit before interpreting an MAE of 5?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-3)

**You’re ready to continue when you can interpret a numerical prediction error in the target’s units** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.3.1 · Salary and Experience Dataset](01-salary-and-experience-dataset.md#salary-and-experience-dataset). There you will put salary measurements on a common time basis before fitting.

<!-- learning-navigation: start 30.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 10 of 22 in this chapter**
> 📍 Course step 474 of 579 · Current lesson 30.3
>
> **[Next → 30.3.1 Salary and Experience Dataset](01-salary-and-experience-dataset.md#salary-and-experience-dataset)**
>
> [← Previous · 30.2.5 Iris Dataset](../02-tabular-classification-datasets/05-iris-dataset.md#iris-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-3)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3.png)

<!-- learning-navigation: end 30.3 bottom -->
