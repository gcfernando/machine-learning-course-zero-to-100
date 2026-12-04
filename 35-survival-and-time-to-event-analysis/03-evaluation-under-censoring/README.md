<!-- node-id: 35.3; role: topic -->
# Evaluation Under Censoring

**By the end of this unit, you can distinguish confirmed survival to a horizon from ending observation early.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [35 Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis) → 35.3 Evaluation Under Censoring

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 35.3.1 | Section | [Compare Models at a Declared Horizon](01-compare-models-at-a-declared-horizon.md#compare-models-at-a-declared-horizon) |

**Build on the parent lesson.** [35 · Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis) introduces how to identify what a seven-day subscription flag leaves unknown about time to an event.

**Before you start.** Follow-up is the time a subject is observed. Censoring means observation ended before the event was seen. A risk set contains subjects still observed and event-free at a stated time. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Evaluation Under Censoring](#lesson-35-3-part-1) · [2. Work it out · Distinguish confirmed survival to a horizon from ending observation early](#lesson-35-3-part-2) · [3. Model and app · What information besides held-out identity does evaluation under censoring need?](#lesson-35-3-part-3) · [Practice and answers](#lesson-35-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 35.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 6 of 7 in this chapter**
> 📍 Course step 535 of 579 · Current lesson 35.3
>
> **[Next → 35.3.1 Compare Models at a Declared Horizon](01-compare-models-at-a-declared-horizon.md#compare-models-at-a-declared-horizon)**
>
> [← Previous · 35.2.1 Estimate Survival and Fit a Cox Model](../02-estimation-and-modeling/01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-3)

<!-- learning-navigation: end 35.3 top -->

</details>

<a id="lesson-35-3-part-1"></a>

<p class="lesson-band"><strong>Topic 35.3 / Steps 1–3 · Evaluation Under Censoring</strong></p>

<a id="lesson-35-3-step-1"></a>

## 1. Introduction: build intuition

A machine observed working through day seven supports a seven-day survival observation. Which pairs can rank a time-to-event prediction?

Evaluate at a fixed horizon on customers excluded from fitting.

<a id="lesson-35-3-step-2"></a>

## 2. What it is and why it matters

If the earlier observed time is a failure, we know that asset failed before the later observation. When the earlier observation is censored, their failure order is unknown. Use distinct observed times for this exercise.

**In the shared project.** Time-to-event analysis asks how long until a defined event. Censoring means observation ends before the exact event time is known. A risk set consists of units still eligible to experience the event at a given time.

<a id="lesson-35-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use event-time methods when timing and follow-up are recorded. A seven-day yes-or-no flag alone cannot specify every event time.

Evaluate survival outcomes with methods that respect uncertain status after censoring.

<a id="lesson-35-3-part-2"></a>

<p class="lesson-band"><strong>Topic 35.3 / Steps 4–5 · Work it out · Distinguish confirmed survival to a horizon from ending observation early</strong></p>

<a id="lesson-35-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![early_event = 1 gives concordant.](../../assets/figures/35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/figures/35-3.png)

Follow the input into the calculation. Higher score means greater risk in this exercise. A known earlier failure with lower predicted risk is discordant. Equal risk scores are tied predictions and receive half credit when computing a concordance index.

<a id="lesson-35-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A machine observed working through day seven supports a seven-day survival observation. Use this case to distinguish confirmed survival to a horizon from ending observation early.

**Worked reasoning.** One last seen working on day two supplies no confirmed day-seven status.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 35.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>early_event</code> | <code>1</code> |
| Line 2 · <code>earlier_score</code> | <code>0.8</code> |
| Line 2 · <code>later_score</code> | <code>0.2</code> |
| Terminal · final line | <code>concordant</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/examples/35-3.py`. [Open the script](examples/35-3.py).

```python
early_event = 1
earlier_score,later_score=0.8,0.2
if not early_event:
    result = 'unknown'
elif earlier_score > later_score:
    result = 'concordant'
elif earlier_score < later_score:
    result = 'discordant'
else:
    result = 'tied prediction'
print(result)
```

Expected output

```text
concordant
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

<a id="lesson-35-3-part-3"></a>

<p class="lesson-band"><strong>Topic 35.3 / Steps 6–7 · Model and app · What information besides held-out identity does evaluation under censoring need?</strong></p>

<a id="lesson-35-3-step-6"></a>

## 6. Show how to apply the concept to a model

Evaluate at a fixed horizon on customers excluded from fitting. Recovering a full survival metric also requires valid follow-up information.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-35-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Recovering a full survival metric also requires valid follow-up information.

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

<a id="quiz-35-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `early_event` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-3.md) · [Fresh retry](practice/35-3.md). Move on when you can justify your output on a new case.

- [35.3.1 Compare Models at a Declared Horizon](01-compare-models-at-a-declared-horizon.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-35-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Evaluate at a fixed horizon on customers excluded from fitting. Recovering a full survival metric also requires valid follow-up information.

**Check your understanding.** What information besides held-out identity does evaluation under censoring need?

**Try it.** A person is lost to follow-up before day 7. Why is coding them as a confirmed seven-day nonsubscriber problematic?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-35-3)

**You’re ready to continue when you can distinguish confirmed survival to a horizon from ending observation early** on the closing exercise and explain how you checked your answer.

**Next unit.** [35.3.1 · Compare Models at a Declared Horizon](01-compare-models-at-a-declared-horizon.md#compare-models-at-a-declared-horizon). There you will compare survival predictions at the same horizon while accounting for incomplete follow-up.

<!-- learning-navigation: start 35.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 6 of 7 in this chapter**
> 📍 Course step 535 of 579 · Current lesson 35.3
>
> **[Next → 35.3.1 Compare Models at a Declared Horizon](01-compare-models-at-a-declared-horizon.md#compare-models-at-a-declared-horizon)**
>
> [← Previous · 35.2.1 Estimate Survival and Fit a Cox Model](../02-estimation-and-modeling/01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-3)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/figures/35-3.png)

<!-- learning-navigation: end 35.3 bottom -->
