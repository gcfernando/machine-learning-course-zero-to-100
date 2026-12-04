<!-- node-id: 15.1.2; role: section -->
# Threshold-Independent Metrics

**By the end of this unit, you can distinguish changing a score ranking from changing one action cutoff.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.1 Classification Metrics](README.md#classification-metrics) → 15.1.2 Threshold-Independent Metrics

**Build on the parent lesson.** [15.1 · Classification Metrics](README.md#classification-metrics) introduces how to derive true and false decisions by crossing actions with observed outcomes.

**Before you start.** A positive case has the target event. A positive prediction is the model or policy saying yes. These two groups can contain different calls. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Threshold-Independent Metrics](#lesson-15-1-2-part-1) · [2. Work it out · Distinguish changing a score ranking from changing one action cutoff](#lesson-15-1-2-part-2) · [3. Model and app · How can identical inputs affect a ranking metric?](#lesson-15-1-2-part-3) · [Practice and answers](#lesson-15-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 4 of 22 in this chapter**
> 📍 Course step 279 of 579 · Current lesson 15.1.2
>
> **[Next → 15.1.3 Probability Calibration](03-probability-calibration.md#probability-calibration)**
>
> [← Previous · 15.1.1 Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1-2)

<!-- learning-navigation: end 15.1.2 top -->

</details>

<a id="lesson-15-1-2-part-1"></a>

<p class="lesson-band"><strong>Section 15.1.2 / Steps 1–3 · Threshold-Independent Metrics</strong></p>

<a id="lesson-15-1-2-step-1"></a>

## 1. Introduction: build intuition

Keep three scores in order and move a threshold across them. What does the position of the first relevant case tell us?

Ranking metrics judge score order over pairs; identical requests tie.

<a id="lesson-15-1-2-step-2"></a>

## 2. What it is and why it matters

Sort scored cases from highest to lowest. When there is one positive, average precision equals precision at its rank. The negative at rank one harms AP even if a later threshold recovers the positive. [Compare AP with trapezoidal area](../../projects/pre-call/model.md) for a tie-aware library example.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with the cases your denominator describes. Change the metric when the decision question changes.

Use threshold-independent ranking metrics when comparing orderings before choosing an operating point.

<a id="lesson-15-1-2-part-2"></a>

<p class="lesson-band"><strong>Section 15.1.2 / Steps 4–5 · Work it out · Distinguish changing a score ranking from changing one action cutoff</strong></p>

<a id="lesson-15-1-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

**Miniature example.**

![rank = 2 gives 0.5.](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-2.png)

Follow the input into the calculation. Moving the positive lower reduces early precision. ROC AUC asks about positive-negative pairs, a different comparison.

<a id="lesson-15-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Keep three scores in order and move a threshold across them. Use this case to distinguish changing a score ranking from changing one action cutoff.

**Worked reasoning.** The set of selected calls changes. The ordering used for a ranking measure remains the same.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.1.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>rank</code> | <code>2</code> |
| Terminal · final line | <code>0.5</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1-2.py`. [Open the script](examples/15-1-2.py).

```python
rank = 2
print(round(1/rank,3))
```

Expected output

```text
0.5
```

<details markdown="1"><summary>Shared project comparison · identity</summary>

**Hand check on the call records.** Compare the two dates and event IDs before removing anything. Preserve both opportunities, keep them together in the split, and score both from their identical inputs.

From the course folder run `python projects/pre-call/course_cases.py identity`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (identity)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `observed_outcomes` = `[0, 1]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for row in train[2:4]:
        print(row["call_id"], row["customer_id"], row["prior_contacts"],
              row["channel"], row["subscribed_within_7d"])

</details>

<a id="lesson-15-1-2-part-3"></a>

<p class="lesson-band"><strong>Section 15.1.2 / Steps 6–7 · Model and app · How can identical inputs affect a ranking metric?</strong></p>

<a id="lesson-15-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

Ranking metrics judge score order over pairs; identical requests tie. A tie can contain one positive and one negative call.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A tie can contain one positive and one negative call.

Two users can send the same model inputs for separate events. Their identical scores remain valid responses even if their later answers differ.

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

<a id="quiz-15-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `rank` to `1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1-2.md) · [Fresh retry](practice/15-1-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Ranking metrics judge score order over pairs; identical requests tie. A tie can contain one positive and one negative call.

**Check your understanding.** How can identical inputs affect a ranking metric?

**Try it.** Would raising the policy cutoff alone change the ROC AUC of the same unaltered probability scores?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-1-2)

**You’re ready to continue when you can distinguish changing a score ranking from changing one action cutoff** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.1.3 · Probability Calibration](03-probability-calibration.md#probability-calibration). There you will compare a predicted probability with the observed frequency in a group.

<!-- learning-navigation: start 15.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 4 of 22 in this chapter**
> 📍 Course step 279 of 579 · Current lesson 15.1.2
>
> **[Next → 15.1.3 Probability Calibration](03-probability-calibration.md#probability-calibration)**
>
> [← Previous · 15.1.1 Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1-2)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-2.png)

<!-- learning-navigation: end 15.1.2 bottom -->
