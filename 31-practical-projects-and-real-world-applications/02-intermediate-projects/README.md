<!-- node-id: 31.2; role: topic -->
# Intermediate Projects

**By the end of this unit, you can extend a working predictor with a fair baseline comparison.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [31 Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications) → 31.2 Intermediate Projects

**Build on the parent lesson.** [31 · Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications) introduces how to assemble evidence that lets another learner repeat one complete project.

**Before you start.** A baseline is a simple reference method. A repeatable project includes the inputs, runnable steps, outputs and a defined comparison. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Intermediate Projects](#lesson-31-2-part-1) · [2. Work it out · Extend a working predictor with a fair baseline comparison](#lesson-31-2-part-2) · [3. Model and app · How could an intermediate project compare more models without spending its final test?](#lesson-31-2-part-3) · [Practice and answers](#lesson-31-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 31.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 31 · 3 of 7 in this chapter**
> 📍 Course step 489 of 579 · Current lesson 31.2
>
> **[Next → 31.3 Advanced / Production Projects](../03-advanced-production-projects/README.md#advanced-production-projects)**
>
> [← Previous · 31.1 Beginner Projects](../01-beginner-projects/README.md#beginner-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-31-2)

<!-- learning-navigation: end 31.2 top -->

</details>

<a id="lesson-31-2-part-1"></a>

<p class="lesson-band"><strong>Topic 31.2 / Steps 1–3 · Intermediate Projects</strong></p>

<a id="lesson-31-2-step-1"></a>

## 1. Introduction: build intuition

Fit a constant baseline and a candidate using the same allowed training data. Is the intermediate project using future information?

Extend the project with a training-only comparison while keeping later calibration, policy and final cohorts untouched.

<a id="lesson-31-2-step-2"></a>

## 2. What it is and why it matters

A demand project knows yesterday's sales and today's planned promotion at the forecast origin. Later returns are not yet available. Accept a proposed input only if its availability timestamp is at or before the frozen cutoff.

**In the shared project.** A project connects one decision to a dataset, a repeatable procedure, an evaluation and a usable result. Its evidence should identify the exact inputs, method and outcome someone else can check.

<a id="lesson-31-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Build the smallest project that tests your claim. Add deployment or monitoring work when the claim requires evidence about operational behavior.

Add candidate comparison after establishing a baseline and repeatable split.

<a id="lesson-31-2-part-2"></a>

<p class="lesson-band"><strong>Topic 31.2 / Steps 4–5 · Work it out · Extend a working predictor with a fair baseline comparison</strong></p>

<a id="lesson-31-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![arrival = 9 gives True.](../../assets/figures/31-practical-projects-and-real-world-applications/02-intermediate-projects/figures/31-2.png)

Follow the input into the calculation. Event time alone is insufficient if records arrive late. Validate the feature timestamp in the dataset constructor.

<a id="lesson-31-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Fit a constant baseline and a candidate using the same allowed training data. Use this case to extend a working predictor with a fair baseline comparison.

**Worked reasoning.** Score both on the same held-out calls before deciding whether the extra complexity helped.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 31.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>arrival</code> | <code>9</code> |
| Line 2 · <code>cutoff</code> | <code>10</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 31-practical-projects-and-real-world-applications/02-intermediate-projects/examples/31-2.py`. [Open the script](examples/31-2.py).

```python
arrival = 9
cutoff=10
print(arrival<=cutoff)
```

Expected output

```text
True
```

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-31-2-part-3"></a>

<p class="lesson-band"><strong>Topic 31.2 / Steps 6–7 · Model and app · How could an intermediate project compare more models without spending its final test?</strong></p>

<a id="lesson-31-2-step-6"></a>

## 6. Show how to apply the concept to a model

Extend the project with a training-only comparison while keeping later calibration, policy and final cohorts untouched.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-31-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Extend the project with a training-only comparison while keeping later calibration, policy and final cohorts untouched.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-31-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `arrival` to `10`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/31-2.md) · [Fresh retry](practice/31-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-31-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Extend the project with a training-only comparison while keeping later calibration, policy and final cohorts untouched.

**Check your understanding.** How could an intermediate project compare more models without spending its final test?

**Try it.** What extra comparison turns a working first predictor into an intermediate model-selection project?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-31-2)

**You’re ready to continue when you can extend a working predictor with a fair baseline comparison** on the closing exercise and explain how you checked your answer.

**Next unit.** [31.3 · Advanced / Production Projects](../03-advanced-production-projects/README.md#advanced-production-projects). There you will distinguish a working local demonstration from evidence needed for deployment.

<!-- learning-navigation: start 31.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 31 · 3 of 7 in this chapter**
> 📍 Course step 489 of 579 · Current lesson 31.2
>
> **[Next → 31.3 Advanced / Production Projects](../03-advanced-production-projects/README.md#advanced-production-projects)**
>
> [← Previous · 31.1 Beginner Projects](../01-beginner-projects/README.md#beginner-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-31-2)
> 🔎 [Open full-size figure](../../assets/figures/31-practical-projects-and-real-world-applications/02-intermediate-projects/figures/31-2.png)

<!-- learning-navigation: end 31.2 bottom -->
