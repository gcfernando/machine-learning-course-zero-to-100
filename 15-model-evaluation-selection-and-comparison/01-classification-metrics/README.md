<!-- node-id: 15.1; role: topic -->
# Classification Metrics

**By the end of this unit, you can derive true and false decisions by crossing actions with observed outcomes.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → 15.1 Classification Metrics

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 15.1.1 | Section | [Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics) |
| 15.1.2 | Section | [Threshold-Independent Metrics](02-threshold-independent-metrics.md#threshold-independent-metrics) |
| 15.1.3 | Section | [Probability Calibration](03-probability-calibration.md#probability-calibration) |
| 15.1.4 | Section | [Decision Thresholds](04-decision-thresholds.md#decision-thresholds) |
| 15.1.5 | Section | [Measure Calibration and Choose a Decision](05-measure-calibration-and-choose-a-decision.md#measure-calibration-and-choose-a-decision) |
| 15.1.6 | Section | [Evaluate a Policy That Sends Some Cases to People](06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people) |

**Build on the parent lesson.** [15 · Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) introduces how to choose a measure that evaluates the part of a prediction system you care about.

**Before you start.** A positive case has the target event. A positive prediction is the model or policy saying yes. These two groups can contain different calls. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Classification Metrics](#lesson-15-1-part-1) · [2. Work it out · Derive true and false decisions by crossing actions with observed outcomes](#lesson-15-1-part-2) · [3. Model and app · Why attach a cutoff to an action-based classification report?](#lesson-15-1-part-3) · [Practice and answers](#lesson-15-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 2 of 22 in this chapter**
> 📍 Course step 277 of 579 · Current lesson 15.1
>
> **[Next → 15.1.1 Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics)**
>
> [← Previous · 15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1)

<!-- learning-navigation: end 15.1 top -->

</details>

<a id="lesson-15-1-part-1"></a>

<p class="lesson-band"><strong>Topic 15.1 / Steps 1–3 · Classification Metrics</strong></p>

<a id="lesson-15-1-step-1"></a>

## 1. Introduction: build intuition

Draw four boxes, one for each yes-or-no action and outcome combination. Which outcome counts as positive?

Count true and false outcomes for the chosen contact action.

<a id="lesson-15-1-step-2"></a>

## 2. What it is and why it matters

In this alert task a late order is positive. Each 1 in the outcome list is one late order. Report its frequency before choosing a comparator. Predicting on time for everyone can appear accurate when few orders arrive late.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with the cases your denominator describes. Change the metric when the decision question changes.

Use classification metrics at a stated cutoff and for a clearly defined positive outcome.

<a id="lesson-15-1-part-2"></a>

<p class="lesson-band"><strong>Topic 15.1 / Steps 4–5 · Work it out · Derive true and false decisions by crossing actions with observed outcomes</strong></p>

<a id="lesson-15-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![labels = [0, 0, 0, 1] gives 0.25.](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1.png)

Follow the input into the calculation. The denominator is all orders with observed mature outcomes.

<a id="lesson-15-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Draw four boxes, one for each yes-or-no action and outcome combination. Use this case to derive true and false decisions by crossing actions with observed outcomes.

**Worked reasoning.** A recommended call without a subscription belongs in the false-positive box.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>labels</code> | <code>[0, 0, 0, 1]</code> |
| Terminal · final line | <code>0.25</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1.py`. [Open the script](examples/15-1.py).

```python
labels = [0, 0, 0, 1]
print(sum(labels)/len(labels))
```

Expected output

```text
0.25
```

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-15-1-part-3"></a>

<p class="lesson-band"><strong>Topic 15.1 / Steps 6–7 · Model and app · Why attach a cutoff to an action-based classification report?</strong></p>

<a id="lesson-15-1-step-6"></a>

## 6. Show how to apply the concept to a model

Count true and false outcomes for the chosen contact action. Record the 0.1 threshold next to every action-based metric.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Record the 0.1 threshold next to every action-based metric.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="quiz-15-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `labels` to `[1, 1, 0, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1.md) · [Fresh retry](practice/15-1.md). Move on when you can justify your output on a new case.

- [15.1.1 Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md)
- [15.1.2 Threshold-Independent Metrics](02-threshold-independent-metrics.md)
- [15.1.3 Probability Calibration](03-probability-calibration.md)
- [15.1.4 Decision Thresholds](04-decision-thresholds.md)
- [15.1.5 Measure Calibration and Choose a Decision](05-measure-calibration-and-choose-a-decision.md)
- [15.1.6 Evaluate a Policy That Sends Some Cases to People](06-evaluate-a-policy-that-sends-some-cases-to-people.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-15-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Count true and false outcomes for the chosen contact action. Record the 0.1 threshold next to every action-based metric.

**Check your understanding.** Why attach a cutoff to an action-based classification report?

**Try it.** If 29 of 96 final outcomes are positive and every call is recommended for contact, how many false positives are there?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-1)

**You’re ready to continue when you can derive true and false decisions by crossing actions with observed outcomes** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.1.1 · Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics). There you will calculate precision and recall using their different denominators.

<!-- learning-navigation: start 15.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 2 of 22 in this chapter**
> 📍 Course step 277 of 579 · Current lesson 15.1
>
> **[Next → 15.1.1 Confusion-Matrix-Based Metrics](01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics)**
>
> [← Previous · 15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1.png)

<!-- learning-navigation: end 15.1 bottom -->
