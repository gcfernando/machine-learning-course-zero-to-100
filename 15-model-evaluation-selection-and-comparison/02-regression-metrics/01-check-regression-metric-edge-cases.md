<!-- node-id: 15.2.1; role: section -->
# Check Regression Metric Edge Cases

**By the end of this unit, you can identify when a regression metric’s denominator vanishes.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.2 Regression Metrics](README.md#regression-metrics) → 15.2.1 Check Regression Metric Edge Cases

**Build on the parent lesson.** [15.2 · Regression Metrics](README.md#regression-metrics) introduces how to calculate absolute and squared errors with their units.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Check Regression Metric Edge Cases](#lesson-15-2-1-part-1) · [2. Work it out · Identify when a regression metric’s denominator vanishes](#lesson-15-2-1-part-2) · [3. Model and app · Why is percentage error relative to an observed zero undefined?](#lesson-15-2-1-part-3) · [Practice and answers](#lesson-15-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 10 of 22 in this chapter**
> 📍 Course step 285 of 579 · Current lesson 15.2.1
>
> **[Next → 15.3 Metrics for Other Tasks](../03-metrics-for-other-tasks/README.md#metrics-for-other-tasks)**
>
> [← Previous · 15.2 Regression Metrics](README.md#regression-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-2-1)

<!-- learning-navigation: end 15.2.1 top -->

</details>

<a id="lesson-15-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 15.2.1 / Steps 1–3 · Check Regression Metric Edge Cases</strong></p>

<a id="lesson-15-2-1-step-1"></a>

## 1. Introduction: build intuition

If every reference duration is five, their mean is five and every deviation from that mean is zero. What if all observed targets are identical?

A percentage error divided by an observed zero has no finite value.

<a id="lesson-15-2-1-step-2"></a>

## 2. What it is and why it matters

R squared compares squared error with variation around the observed mean. Three identical observations leave zero baseline variation. Report the undefined or nonfinite value explicitly alongside a metric with meaningful units. Scikit-learn offers a finite-value substitution; the linked project tests both behavior and assumptions.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Inspect constant and zero targets before interpreting relative or variance-normalized error measures.

<a id="lesson-15-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 15.2.1 / Steps 4–5 · Work it out · Identify when a regression metric’s denominator vanishes</strong></p>

<a id="lesson-15-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Two subscriptions appear among four opportunities, and the same customer contributes two rows.

**Miniature example.**

![pred = [3, 3, 3] gives 0.0.](../../assets/figures/15-model-evaluation-selection-and-comparison/02-regression-metrics/figures/15-2-1.png)

Follow the input into the calculation. A finite mean absolute error can describe this data even when the ordinary R-squared denominator vanishes.

<a id="lesson-15-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If every reference duration is five, their mean is five and every deviation from that mean is zero. Use this case to identify when a regression metric’s denominator vanishes.

**Worked reasoning.** A ratio that divides by their total squared deviation needs special handling.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>pred</code> | <code>[3, 3, 3]</code> |
| Line 2 · <code>truth</code> | <code>[3, 3, 3]</code> |
| Terminal · final line | <code>0.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/02-regression-metrics/examples/15-2-1.py`. [Open the script](examples/15-2-1.py).

```python
pred = [3, 3, 3]
truth=[3,3,3]
print(round(sum(abs(a-b) for a,b in zip(truth,pred))/3,3))
```

Expected output

```text
0.0
```

<details markdown="1"><summary>Shared project comparison · frequency</summary>

**Hand check on the call records.** Add the outcome flags: 1 + 0 + 0 + 1 = 2. Divide by four calls to get 0.5. Extending the same count to all training calls gives 28/96, about 0.292.

From the course folder run `python projects/pre-call/course_cases.py frequency`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (frequency)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `share` = `0.5`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [row["subscribed_within_7d"] for row in train[:4]]
    print(sum(flags), len(flags), sum(flags) / len(flags))

</details>

<a id="lesson-15-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 15.2.1 / Steps 6–7 · Model and app · Why is percentage error relative to an observed zero undefined?</strong></p>

<a id="lesson-15-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

A percentage error divided by an observed zero has no finite value. The subscription table has genuine zero outcomes.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The subscription table has genuine zero outcomes.

The displayed estimate is for the entered count and channel. To show a sample proportion instead you would need to define which historical calls belong in its denominator.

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

<a id="quiz-15-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `pred` to `[2, 3, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-2-1.md) · [Fresh retry](practice/15-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A percentage error divided by an observed zero has no finite value. The subscription table has genuine zero outcomes.

**Check your understanding.** Why is percentage error relative to an observed zero undefined?

**Try it.** Two observed duration targets both equal 4. Why is the usual R-squared denominator zero?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-2-1)

**You’re ready to continue when you can identify when a regression metric’s denominator vanishes** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.3 · Metrics for Other Tasks](../03-metrics-for-other-tasks/README.md#metrics-for-other-tasks). There you will define an error in the units of the actual prediction task.

<!-- learning-navigation: start 15.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 10 of 22 in this chapter**
> 📍 Course step 285 of 579 · Current lesson 15.2.1
>
> **[Next → 15.3 Metrics for Other Tasks](../03-metrics-for-other-tasks/README.md#metrics-for-other-tasks)**
>
> [← Previous · 15.2 Regression Metrics](README.md#regression-metrics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-2-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/02-regression-metrics/figures/15-2-1.png)

<!-- learning-navigation: end 15.2.1 bottom -->
