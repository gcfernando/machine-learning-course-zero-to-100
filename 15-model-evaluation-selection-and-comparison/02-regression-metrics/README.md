<!-- node-id: 15.2; role: topic -->
# Regression Metrics

**By the end of this unit, you can calculate absolute and squared errors with their units.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → 15.2 Regression Metrics

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 15.2.1 | Section | [Check Regression Metric Edge Cases](01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases) |

**Build on the parent lesson.** [15 · Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) introduces how to choose a measure that evaluates the part of a prediction system you care about.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Regression Metrics](#lesson-15-2-part-1) · [2. Work it out · Calculate absolute and squared errors with their units](#lesson-15-2-part-2) · [3. Model and app · What does squared error measure when the target is zero or one?](#lesson-15-2-part-3) · [Practice and answers](#lesson-15-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 9 of 22 in this chapter**
> 📍 Course step 284 of 579 · Current lesson 15.2
>
> **[Next → 15.2.1 Check Regression Metric Edge Cases](01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases)**
>
> [← Previous · 15.1.6 Evaluate a Policy That Sends Some Cases to People](../01-classification-metrics/06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-2)

<!-- learning-navigation: end 15.2 top -->

</details>

<a id="lesson-15-2-part-1"></a>

<p class="lesson-band"><strong>Topic 15.2 / Steps 1–3 · Regression Metrics</strong></p>

<a id="lesson-15-2-step-1"></a>

## 1. Introduction: build intuition

A predicted duration of six minutes and an observed four differ by two minutes. How big are the forecast mistakes?

Work one numerical residual by hand.

<a id="lesson-15-2-step-2"></a>

## 2. What it is and why it matters

Errors in minutes are predicted minus observed. Taking absolute values before averaging prevents a two-minute early forecast from cancelling a two-minute late one. The result retains units of minutes.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Use regression metrics for continuous targets and state the target unit.

<a id="lesson-15-2-part-2"></a>

<p class="lesson-band"><strong>Topic 15.2 / Steps 4–5 · Work it out · Calculate absolute and squared errors with their units</strong></p>

<a id="lesson-15-2-step-4"></a>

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

![errors = [-2, 2, 5] gives 3.0.](../../assets/figures/15-model-evaluation-selection-and-comparison/02-regression-metrics/figures/15-2.png)

Follow the input into the calculation. Squaring first instead makes larger errors count disproportionately; take the square root to return to minutes.

<a id="lesson-15-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A predicted duration of six minutes and an observed four differ by two minutes. Use this case to calculate absolute and squared errors with their units.

**Worked reasoning.** Its absolute error is two minutes and its squared error is four squared minutes.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>errors</code> | <code>[-2, 2, 5]</code> |
| Terminal · final line | <code>3.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/02-regression-metrics/examples/15-2.py`. [Open the script](examples/15-2.py).

```python
errors = [-2, 2, 5]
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

<a id="lesson-15-2-part-3"></a>

<p class="lesson-band"><strong>Topic 15.2 / Steps 6–7 · Model and app · What does squared error measure when the target is zero or one?</strong></p>

<a id="lesson-15-2-step-6"></a>

## 6. Show how to apply the concept to a model

Work one numerical residual by hand. For binary events the squared residual measures probability error even though the outcome is zero or one.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

For binary events the squared residual measures probability error even though the outcome is zero or one.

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

<a id="quiz-15-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `errors` to `[-3, 0, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-2.md) · [Fresh retry](practice/15-2.md). Move on when you can justify your output on a new case.

- [15.2.1 Check Regression Metric Edge Cases](01-check-regression-metric-edge-cases.md)

[Chapter](../README.md) · [Home](../../README.md)

> [!TIP]
> [Calculate squared, percentage and R-squared metrics with their edge cases](../metric-contract-lab.md#numeric-prediction-and-regression-edge-cases).

<a id="lesson-15-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Work one numerical residual by hand. For binary events the squared residual measures probability error even though the outcome is zero or one.

**Check your understanding.** What does squared error measure when the target is zero or one?

**Try it.** A duration estimate is 7 minutes and the observation is 5. What are its absolute and squared errors?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-2)

**You’re ready to continue when you can calculate absolute and squared errors with their units** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.2.1 · Check Regression Metric Edge Cases](01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases). There you will identify when a regression metric’s denominator vanishes.

<!-- learning-navigation: start 15.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 9 of 22 in this chapter**
> 📍 Course step 284 of 579 · Current lesson 15.2
>
> **[Next → 15.2.1 Check Regression Metric Edge Cases](01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases)**
>
> [← Previous · 15.1.6 Evaluate a Policy That Sends Some Cases to People](../01-classification-metrics/06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-2)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/02-regression-metrics/figures/15-2.png)

<!-- learning-navigation: end 15.2 bottom -->
