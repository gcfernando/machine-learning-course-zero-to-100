<!-- node-id: 15.5; role: topic -->
# Error Analysis

**By the end of this unit, you can compare errors across a meaningful slice of evaluation calls.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → 15.5 Error Analysis

**Build on the parent lesson.** [15 · Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) introduces how to choose a measure that evaluates the part of a prediction system you care about.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Error Analysis](#lesson-15-5-part-1) · [2. Work it out · Compare errors across a meaningful slice of evaluation calls](#lesson-15-5-part-2) · [3. Model and app · Can you infer why a customer subscribed from a pair with equal inputs?](#lesson-15-5-part-3) · [Practice and answers](#lesson-15-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 14 of 22 in this chapter**
> 📍 Course step 289 of 579 · Current lesson 15.5
>
> **[Next → 15.6 Model Selection and Comparison](../06-model-selection-and-comparison/README.md#model-selection-and-comparison)**
>
> [← Previous · 15.4 Visualization for Model Evaluation](../04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-5)

<!-- learning-navigation: end 15.5 top -->

</details>

<a id="lesson-15-5-part-1"></a>

<p class="lesson-band"><strong>Topic 15.5 / Steps 1–3 · Error Analysis</strong></p>

<a id="lesson-15-5-step-1"></a>

## 1. Introduction: build intuition

Mark calls with originally blank counts before any filling. Which slice deserves investigation?

Trace two identical requests with opposite outcomes.

<a id="lesson-15-5-step-2"></a>

## 2. What it is and why it matters

Two depots have equal counts of two errors, but only four orders come from the first and twenty from the second. Compare within-slice rates using their own denominators. Small samples and repeated customers make rates noisy.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Slice errors by conditions available for the intended review and report small group sizes.

<a id="lesson-15-5-part-2"></a>

<p class="lesson-band"><strong>Topic 15.5 / Steps 4–5 · Work it out · Compare errors across a meaningful slice of evaluation calls</strong></p>

<a id="lesson-15-5-step-4"></a>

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

![n = 4 gives 0.5.](../../assets/figures/15-model-evaluation-selection-and-comparison/05-error-analysis/figures/15-5.png)

Follow the input into the calculation. Review raw cases and data collection before attributing the difference to the model.

<a id="lesson-15-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Mark calls with originally blank counts before any filling. Use this case to compare errors across a meaningful slice of evaluation calls.

**Worked reasoning.** Compute error separately for marked and unmarked calls, then compare their sizes and uncertainty.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>n</code> | <code>4</code> |
| Terminal · final line | <code>0.5</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/05-error-analysis/examples/15-5.py`. [Open the script](examples/15-5.py).

```python
n = 4
print(2/n)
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

<a id="lesson-15-5-part-3"></a>

<p class="lesson-band"><strong>Topic 15.5 / Steps 6–7 · Model and app · Can you infer why a customer subscribed from a pair with equal inputs?</strong></p>

<a id="lesson-15-5-step-6"></a>

## 6. Show how to apply the concept to a model

Trace two identical requests with opposite outcomes. Observing an error is easier than attributing it to a particular input.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Observing an error is easier than attributing it to a particular input.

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

<a id="quiz-15-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `n` to `20`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-5.md) · [Fresh retry](practice/15-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-15-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Trace two identical requests with opposite outcomes. Observing an error is easier than attributing it to a particular input.

**Check your understanding.** Can you infer why a customer subscribed from a pair with equal inputs?

**Try it.** How would you investigate whether blank contact counts are associated with larger prediction errors?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-5)

**You’re ready to continue when you can compare errors across a meaningful slice of evaluation calls** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.6 · Model Selection and Comparison](../06-model-selection-and-comparison/README.md#model-selection-and-comparison). There you will declare an evaluation rule for choosing between competing models.

<!-- learning-navigation: start 15.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 14 of 22 in this chapter**
> 📍 Course step 289 of 579 · Current lesson 15.5
>
> **[Next → 15.6 Model Selection and Comparison](../06-model-selection-and-comparison/README.md#model-selection-and-comparison)**
>
> [← Previous · 15.4 Visualization for Model Evaluation](../04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-5)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/05-error-analysis/figures/15-5.png)

<!-- learning-navigation: end 15.5 bottom -->
