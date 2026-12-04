<!-- node-id: 15.1.5; role: section -->
# Measure Calibration and Choose a Decision

**By the end of this unit, you can separate checking probability calibration from choosing a contact decision.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.1 Classification Metrics](README.md#classification-metrics) → 15.1.5 Measure Calibration and Choose a Decision

**Build on the parent lesson.** [15.1 · Classification Metrics](README.md#classification-metrics) introduces how to derive true and false decisions by crossing actions with observed outcomes.

**Before you start.** A positive case has the target event. A positive prediction is the model or policy saying yes. These two groups can contain different calls. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Measure Calibration and Choose a Decision](#lesson-15-1-5-part-1) · [2. Work it out · Separate checking probability calibration from choosing a contact decision](#lesson-15-1-5-part-2) · [3. Model and app · Which cohorts serve calibration and threshold selection?](#lesson-15-1-5-part-3) · [Practice and answers](#lesson-15-1-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.1.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 7 of 22 in this chapter**
> 📍 Course step 282 of 579 · Current lesson 15.1.5
>
> **[Next → 15.1.6 Evaluate a Policy That Sends Some Cases to People](06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people)**
>
> [← Previous · 15.1.4 Decision Thresholds](04-decision-thresholds.md#decision-thresholds)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1-5)

<!-- learning-navigation: end 15.1.5 top -->

</details>

<a id="lesson-15-1-5-part-1"></a>

<p class="lesson-band"><strong>Section 15.1.5 / Steps 1–3 · Measure Calibration and Choose a Decision</strong></p>

<a id="lesson-15-1-5-step-1"></a>

## 1. Introduction: build intuition

A probability curve can improve while the chosen action stays the same. Can a calibrated score still be expensive?

Use the second cohort to calibrate probabilities and the third to choose the action threshold.

<a id="lesson-15-1-5-step-2"></a>

## 2. What it is and why it matters

With an event probability p, an unnecessary alert costs two points and a missed event costs eight. Expected alert cost is twice the non-event probability. Expected silence cost is eight times p. In the worked case p=0.25, 1.5 points for an alert beats 2 for silence. These costs assume the declared action/outcome table.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-1-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with the cases your denominator describes. Change the metric when the decision question changes.

Calibrate probability and choose policy in distinct steps when both depend on labeled outcomes.

<a id="lesson-15-1-5-part-2"></a>

<p class="lesson-band"><strong>Section 15.1.5 / Steps 4–5 · Work it out · Separate checking probability calibration from choosing a contact decision</strong></p>

<a id="lesson-15-1-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![p = 0.25 gives alert.](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-5.png)

Follow the input into the calculation. A probability model and its chosen action have different jobs. Calibrate on one cohort, select policy on another and evaluate once.

<a id="lesson-15-1-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A probability curve can improve while the chosen action stays the same. Use this case to separate checking probability calibration from choosing a contact decision.

**Worked reasoning.** Fit the probability mapping first, then select the cutoff using the separate policy group.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.1.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>p</code> | <code>0.25</code> |
| Line 2 · <code>alert</code> | <code>1.5</code> |
| Line 3 · <code>silent</code> | <code>2</code> |
| Terminal · final line | <code>alert</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1-5.py`. [Open the script](examples/15-1-5.py).

```python
p = 0.25
alert=2*(1-p)
silent=8*p
print('alert' if alert<silent else 'silent')
```

Expected output

```text
alert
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

<a id="lesson-15-1-5-part-3"></a>

<p class="lesson-band"><strong>Section 15.1.5 / Steps 6–7 · Model and app · Which cohorts serve calibration and threshold selection?</strong></p>

<a id="lesson-15-1-5-step-6"></a>

## 6. Show how to apply the concept to a model

Use the second cohort to calibrate probabilities and the third to choose the action threshold. Save both decisions before the final test.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-1-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Save both decisions before the final test.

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

<a id="quiz-15-1-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `p` to `0.1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1-5.md) · [Fresh retry](practice/15-1-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-1-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use the second cohort to calibrate probabilities and the third to choose the action threshold. Save both decisions before the final test.

**Check your understanding.** Which cohorts serve calibration and threshold selection?

**Try it.** Where would you fit a probability calibration mapping, and where would you select a contact policy using that mapping?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-1-5)

**You’re ready to continue when you can separate checking probability calibration from choosing a contact decision** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.1.6 · Evaluate a Policy That Sends Some Cases to People](06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people). There you will calculate the share of cases automated and the share sent to a person.

<!-- learning-navigation: start 15.1.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 7 of 22 in this chapter**
> 📍 Course step 282 of 579 · Current lesson 15.1.5
>
> **[Next → 15.1.6 Evaluate a Policy That Sends Some Cases to People](06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people)**
>
> [← Previous · 15.1.4 Decision Thresholds](04-decision-thresholds.md#decision-thresholds)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1-5)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-5.png)

<!-- learning-navigation: end 15.1.5 bottom -->
