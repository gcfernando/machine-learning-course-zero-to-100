<!-- node-id: 11.4; role: topic -->
# Stacking and Blending

**By the end of this unit, you can identify overly optimistic inputs to a stacking model.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [11 Ensemble Learning](../README.md#ensemble-learning) → 11.4 Stacking and Blending

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 11.4.1 | Section | [Build and Verify an Out-of-Fold Stack](01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack) |

**Build on the parent lesson.** [11 · Ensemble Learning](../README.md#ensemble-learning) introduces how to combine candidate predictions under a declared weighting rule.

**Before you start.** An ensemble combines several fitted rules. A base learner is one contributing rule. [Revisit 10.7 · Decision Trees](../../10-supervised-learning/07-decision-trees/README.md#read-a-root-split-and-its-leaves).

<!-- unit-reading-map -->

**In this unit**

[1. Stacking and Blending](#lesson-11-4-part-1) · [2. Work it out · Identify overly optimistic inputs to a stacking model](#lesson-11-4-part-2) · [3. Model and app · Why must a model that combines predictors see held-out base predictions?](#lesson-11-4-part-3) · [Practice and answers](#lesson-11-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 11.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 10 of 12 in this chapter**
> 📍 Course step 216 of 579 · Current lesson 11.4
>
> **[Next → 11.4.1 Build and Verify an Out-of-Fold Stack](01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack)**
>
> [← Previous · 11.3.3 Modern Gradient Boosting Libraries](../03-boosting/03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-4)

<!-- learning-navigation: end 11.4 top -->

</details>

<a id="lesson-11-4-part-1"></a>

<p class="lesson-band"><strong>Topic 11.4 / Steps 1–3 · Stacking and Blending</strong></p>

<a id="lesson-11-4-step-1"></a>

## 1. Introduction: build intuition

If the first model memorizes a training call, its prediction on that call makes an unrealistically easy input to the second model. Which predictions can train a combiner?

A learner that combines other models needs predictions for rows excluded from their fitting.

<a id="lesson-11-4-step-2"></a>

## 2. What it is and why it matters

A stacker learns how to combine several predictions. Each row used to train the stacker needs predictions from base learners that did not fit that row. In blending a reserved development subset supplies such predictions. Suppose a development fit froze weights 0.25 and 0.75. Apply them unchanged to two forecasts.

**In the shared project.** An ensemble combines multiple fitted rules. Averaging probabilities gives a combined estimate. Combining highly similar mistakes can leave much of the original error in place.

<a id="lesson-11-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use an ensemble when its members provide useful differences. Evaluate whether the improvement pays for the added computation.

Stack when base learners provide complementary evidence and out-of-sample predictions are available for the combiner.

<a id="lesson-11-4-part-2"></a>

<p class="lesson-band"><strong>Topic 11.4 / Steps 4–5 · Work it out · Identify overly optimistic inputs to a stacking model</strong></p>

<a id="lesson-11-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![forecasts = [4, 8] gives 7.0.](../../assets/figures/11-ensemble-learning/04-stacking-and-blending/figures/11-4.png)

Follow the input into the calculation. A learned weight is another model parameter. Tuning it on final outcomes consumes the holdout.

<a id="lesson-11-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the first model memorizes a training call, its prediction on that call makes an unrealistically easy input to the second model. Use this case to identify overly optimistic inputs to a stacking model.

**Worked reasoning.** Generate that training input from a fit excluding the call’s group.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 11.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>forecasts</code> | <code>[4, 8]</code> |
| Terminal · final line | <code>7.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 11-ensemble-learning/04-stacking-and-blending/examples/11-4.py`. [Open the script](examples/11-4.py).

```python
forecasts = [4, 8]
print(.25*forecasts[0] + .75*forecasts[1])
```

Expected output

```text
7.0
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

<a id="lesson-11-4-part-3"></a>

<p class="lesson-band"><strong>Topic 11.4 / Steps 6–7 · Model and app · Why must a model that combines predictors see held-out base predictions?</strong></p>

<a id="lesson-11-4-step-6"></a>

## 6. Show how to apply the concept to a model

A learner that combines other models needs predictions for rows excluded from their fitting. Otherwise it learns from overly optimistic scores.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-11-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Otherwise it learns from overly optimistic scores.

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

<a id="quiz-11-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `forecasts` to `[8, 4]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-4.md) · [Fresh retry](practice/11-4.md). Move on when you can justify your output on a new case.

- [11.4.1 Build and Verify an Out-of-Fold Stack](01-build-and-verify-an-out-of-fold-stack.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-11-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A learner that combines other models needs predictions for rows excluded from their fitting. Otherwise it learns from overly optimistic scores.

**Check your understanding.** Why must a model that combines predictors see held-out base predictions?

**Try it.** A stacking model sees base predictions made on the same rows the base learner fitted. What comparison would reveal the problem?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-11-4)

**You’re ready to continue when you can identify overly optimistic inputs to a stacking model** on the closing exercise and explain how you checked your answer.

**Next unit.** [11.4.1 · Build and Verify an Out-of-Fold Stack](01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack). There you will check coverage and group separation in out-of-fold predictions.

<!-- learning-navigation: start 11.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 10 of 12 in this chapter**
> 📍 Course step 216 of 579 · Current lesson 11.4
>
> **[Next → 11.4.1 Build and Verify an Out-of-Fold Stack](01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack)**
>
> [← Previous · 11.3.3 Modern Gradient Boosting Libraries](../03-boosting/03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-4)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/04-stacking-and-blending/figures/11-4.png)

<!-- learning-navigation: end 11.4 bottom -->
