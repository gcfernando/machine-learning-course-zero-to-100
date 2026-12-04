<!-- node-id: 15.6.2; role: section -->
# Statistical Comparison

**By the end of this unit, you can preserve pairing and customer grouping when comparing two models.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.6 Model Selection and Comparison](README.md#model-selection-and-comparison) → 15.6.2 Statistical Comparison

**Build on the parent lesson.** [15.6 · Model Selection and Comparison](README.md#model-selection-and-comparison) introduces how to declare an evaluation rule for choosing between competing models.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Statistical Comparison](#lesson-15-6-2-part-1) · [2. Work it out · Preserve pairing and customer grouping when comparing two models](#lesson-15-6-2-part-2) · [3. Model and app · Why resample by customer when comparing results?](#lesson-15-6-2-part-3) · [Practice and answers](#lesson-15-6-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.6.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 17 of 22 in this chapter**
> 📍 Course step 292 of 579 · Current lesson 15.6.2
>
> **[Next → 15.6.3 Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md#information-criteria-statistical-models)**
>
> [← Previous · 15.6.1 Selection Principles](01-selection-principles.md#selection-principles)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-6-2)

<!-- learning-navigation: end 15.6.2 top -->

</details>

<a id="lesson-15-6-2-part-1"></a>

<p class="lesson-band"><strong>Section 15.6.2 / Steps 1–3 · Statistical Comparison</strong></p>

<a id="lesson-15-6-2-step-1"></a>

## 1. Introduction: build intuition

Write two losses beside the same call ID. Why pair results on the same cases?

Resample customers as pairs of calls when estimating variation.

<a id="lesson-15-6-2-step-2"></a>

## 2. What it is and why it matters

Subtract each candidate error from its baseline error on the identical order. The differences remove some order-level variation. Randomization or bootstrap should respect dependent units; overlapping folds are not independent replicates.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-6-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Use paired or grouped comparisons when candidates score the same customers.

<a id="lesson-15-6-2-part-2"></a>

<p class="lesson-band"><strong>Section 15.6.2 / Steps 4–5 · Work it out · Preserve pairing and customer grouping when comparing two models</strong></p>

<a id="lesson-15-6-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

**Miniature example.**

![differences = [1, -1, 3] gives 1.](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-2.png)

Follow the input into the calculation. A zero average can hide large opposing changes. Keep the paired distribution and sample size.

<a id="lesson-15-6-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write two losses beside the same call ID. Use this case to preserve pairing and customer grouping when comparing two models.

**Worked reasoning.** When resampling a customer, carry both models’ entries for all of that customer’s calls together.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.6.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>differences</code> | <code>[1, -1, 3]</code> |
| Terminal · final line | <code>1</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/examples/15-6-2.py`. [Open the script](examples/15-6-2.py).

```python
differences = [1, -1, 3]
from statistics import mean
print(mean(differences))
```

Expected output

```text
1
```

<details markdown="1"><summary>Shared project comparison · uncertainty</summary>

**Hand check on the call records.** Draw 48 training customers with replacement, including both calls whenever a customer is picked. A draw still contains 96 events. Repeat 1,000 times with seed 42 and take the middle 95% of the resulting rates; the endpoints round to 0.2289 and 0.3646.

From the course folder run `python projects/pre-call/course_cases.py uncertainty`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (uncertainty)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    sample = run(["uncertainty"])["uncertainty"]
    print(sample["customers"], sample["resamples"], sample["percentile_interval"])

</details>

<a id="lesson-15-6-2-part-3"></a>

<p class="lesson-band"><strong>Section 15.6.2 / Steps 6–7 · Model and app · Why resample by customer when comparing results?</strong></p>

<a id="lesson-15-6-2-step-6"></a>

## 6. Show how to apply the concept to a model

Resample customers as pairs of calls when estimating variation. An interval from individual call draws ignores the paired design.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-6-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

An interval from individual call draws ignores the paired design.

The displayed number is a single calibrated estimate. The separate resampling interval measures uncertainty about a group rate and has no field in this response.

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

<a id="quiz-15-6-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `differences` to `[0, 0, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-6-2.md) · [Fresh retry](practice/15-6-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-6-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Resample customers as pairs of calls when estimating variation. An interval from individual call draws ignores the paired design.

**Check your understanding.** Why resample by customer when comparing results?

**Try it.** Both candidates score the same customers twice. What should stay together in a resampling comparison?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-6-2)

**You’re ready to continue when you can preserve pairing and customer grouping when comparing two models** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.6.3 · Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md#information-criteria-statistical-models). There you will identify the fit and complexity information needed for an information criterion.

<!-- learning-navigation: start 15.6.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 17 of 22 in this chapter**
> 📍 Course step 292 of 579 · Current lesson 15.6.2
>
> **[Next → 15.6.3 Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md#information-criteria-statistical-models)**
>
> [← Previous · 15.6.1 Selection Principles](01-selection-principles.md#selection-principles)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-6-2)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-2.png)

<!-- learning-navigation: end 15.6.2 bottom -->
