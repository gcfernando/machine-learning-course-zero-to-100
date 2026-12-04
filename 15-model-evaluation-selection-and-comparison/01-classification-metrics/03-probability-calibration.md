<!-- node-id: 15.1.3; role: section -->
# Probability Calibration

**By the end of this unit, you can compare a predicted probability with the observed frequency in a group.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.1 Classification Metrics](README.md#classification-metrics) → 15.1.3 Probability Calibration

**Build on the parent lesson.** [15.1 · Classification Metrics](README.md#classification-metrics) introduces how to derive true and false decisions by crossing actions with observed outcomes.

**Before you start.** A positive case has the target event. A positive prediction is the model or policy saying yes. These two groups can contain different calls. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Probability Calibration](#lesson-15-1-3-part-1) · [2. Work it out · Compare a predicted probability with the observed frequency in a group](#lesson-15-1-3-part-2) · [3. Model and app · Can a single successful call prove a 33% forecast was calibrated?](#lesson-15-1-3-part-3) · [Practice and answers](#lesson-15-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 5 of 22 in this chapter**
> 📍 Course step 280 of 579 · Current lesson 15.1.3
>
> **[Next → 15.1.4 Decision Thresholds](04-decision-thresholds.md#decision-thresholds)**
>
> [← Previous · 15.1.2 Threshold-Independent Metrics](02-threshold-independent-metrics.md#threshold-independent-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1-3)

<!-- learning-navigation: end 15.1.3 top -->

</details>

<a id="lesson-15-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 15.1.3 / Steps 1–3 · Probability Calibration</strong></p>

<a id="lesson-15-1-3-step-1"></a>

## 1. Introduction: build intuition

Ten calls near 0.4 would yield four subscriptions on average if that chance described them well. Are probabilities reliable within a score group?

A 33% estimate concerns a group of similar opportunities.

<a id="lesson-15-1-3-step-2"></a>

## 2. What it is and why it matters

Four orders receive probability 0.25. One later arrives late. The group's observed event frequency matches the prediction. Reliability over many score groups also requires counts and uncertainty; a four-order bin is weak evidence.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with the cases your denominator describes. Change the metric when the decision question changes.

Check calibration when users interpret model output as a probability.

<a id="lesson-15-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 15.1.3 / Steps 4–5 · Work it out · Compare a predicted probability with the observed frequency in a group</strong></p>

<a id="lesson-15-1-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![late = 1 gives 0.25 0.0.](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-3.png)

Follow the input into the calculation. Subtract predicted probability from observed frequency. A positive gap means the group was underpredicted.

<a id="lesson-15-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Ten calls near 0.4 would yield four subscriptions on average if that chance described them well. Use this case to compare a predicted probability with the observed frequency in a group.

**Worked reasoning.** Compare the observed fraction and the group size before drawing a conclusion.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>late</code> | <code>1</code> |
| Terminal · final line | <code>0.25 0.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1-3.py`. [Open the script](examples/15-1-3.py).

```python
late = 1
print(late/4, late/4-.25)
```

Expected output

```text
0.25 0.0
```

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-15-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 15.1.3 / Steps 6–7 · Model and app · Can a single successful call prove a 33% forecast was calibrated?</strong></p>

<a id="lesson-15-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

A 33% estimate concerns a group of similar opportunities. One subscription alone cannot tell whether that probability is calibrated.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

One subscription alone cannot tell whether that probability is calibrated.

The browser rounds only for display. The backend compares the unrounded probability to the saved cutoff before returning the action.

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

<a id="quiz-15-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `late` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1-3.md) · [Fresh retry](practice/15-1-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A 33% estimate concerns a group of similar opportunities. One subscription alone cannot tell whether that probability is calibrated.

**Check your understanding.** Can a single successful call prove a 33% forecast was calibrated?

**Try it.** Suppose 20 calls each receive a probability near 0.3 and six subscribe. Compare their observed and predicted rates.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-1-3)

**You’re ready to continue when you can compare a predicted probability with the observed frequency in a group** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.1.4 · Decision Thresholds](04-decision-thresholds.md#decision-thresholds). There you will apply a declared cutoff including its boundary value.

<!-- learning-navigation: start 15.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 5 of 22 in this chapter**
> 📍 Course step 280 of 579 · Current lesson 15.1.3
>
> **[Next → 15.1.4 Decision Thresholds](04-decision-thresholds.md#decision-thresholds)**
>
> [← Previous · 15.1.2 Threshold-Independent Metrics](02-threshold-independent-metrics.md#threshold-independent-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1-3)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-3.png)

<!-- learning-navigation: end 15.1.3 bottom -->
