<!-- node-id: 15.6.1; role: section -->
# Selection Principles

**By the end of this unit, you can keep model selection evidence distinct from a final performance estimate.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.6 Model Selection and Comparison](README.md#model-selection-and-comparison) → 15.6.1 Selection Principles

**Build on the parent lesson.** [15.6 · Model Selection and Comparison](README.md#model-selection-and-comparison) introduces how to declare an evaluation rule for choosing between competing models.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Selection Principles](#lesson-15-6-1-part-1) · [2. Work it out · Keep model selection evidence distinct from a final performance estimate](#lesson-15-6-1-part-2) · [3. Model and app · Why keep repeated opportunities together during selection?](#lesson-15-6-1-part-3) · [Practice and answers](#lesson-15-6-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 16 of 22 in this chapter**
> 📍 Course step 291 of 579 · Current lesson 15.6.1
>
> **[Next → 15.6.2 Statistical Comparison](02-statistical-comparison.md#statistical-comparison)**
>
> [← Previous · 15.6 Model Selection and Comparison](README.md#model-selection-and-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-6-1)

<!-- learning-navigation: end 15.6.1 top -->

</details>

<a id="lesson-15-6-1-part-1"></a>

<p class="lesson-band"><strong>Section 15.6.1 / Steps 1–3 · Selection Principles</strong></p>

<a id="lesson-15-6-1-step-1"></a>

## 1. Introduction: build intuition

If ten candidates compete on the same final score, the winner benefited from that selection. When would you keep a simpler model?

Separate candidate selection from the final assessment.

<a id="lesson-15-6-1-step-2"></a>

## 2. What it is and why it matters

The baseline costs five minutes of error per case. Deployment requires at least a one-minute reduction to justify additional processing. Ties at the minimum qualify under the predeclared rule.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-6-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Declare the selection criterion and untouched final data before choosing among models.

<a id="lesson-15-6-1-part-2"></a>

<p class="lesson-band"><strong>Section 15.6.1 / Steps 4–5 · Work it out · Keep model selection evidence distinct from a final performance estimate</strong></p>

<a id="lesson-15-6-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![candidate = 4.0 gives True.](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-1.png)

Follow the input into the calculation. Selecting this requirement after seeing final results would compromise the holdout.

<a id="lesson-15-6-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If ten candidates compete on the same final score, the winner benefited from that selection. Use this case to keep model selection evidence distinct from a final performance estimate.

**Worked reasoning.** Use a separate development group to choose it.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.6.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>candidate</code> | <code>4</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/examples/15-6-1.py`. [Open the script](examples/15-6-1.py).

```python
candidate = 4.0
print(5-candidate>=1)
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

<a id="lesson-15-6-1-part-3"></a>

<p class="lesson-band"><strong>Section 15.6.1 / Steps 6–7 · Model and app · Why keep repeated opportunities together during selection?</strong></p>

<a id="lesson-15-6-1-step-6"></a>

## 6. Show how to apply the concept to a model

Separate candidate selection from the final assessment. Holding customers together guards against repeated events inflating the result.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-6-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Holding customers together guards against repeated events inflating the result.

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

<a id="quiz-15-6-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `candidate` to `4.3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-6-1.md) · [Fresh retry](practice/15-6-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-6-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Separate candidate selection from the final assessment. Holding customers together guards against repeated events inflating the result.

**Check your understanding.** Why keep repeated opportunities together during selection?

**Try it.** Can a candidate chosen for best final-cohort score use that same score as its independent performance estimate?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-6-1)

**You’re ready to continue when you can keep model selection evidence distinct from a final performance estimate** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.6.2 · Statistical Comparison](02-statistical-comparison.md#statistical-comparison). There you will preserve pairing and customer grouping when comparing two models.

<!-- learning-navigation: start 15.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 16 of 22 in this chapter**
> 📍 Course step 291 of 579 · Current lesson 15.6.1
>
> **[Next → 15.6.2 Statistical Comparison](02-statistical-comparison.md#statistical-comparison)**
>
> [← Previous · 15.6 Model Selection and Comparison](README.md#model-selection-and-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-6-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-1.png)

<!-- learning-navigation: end 15.6.1 bottom -->
