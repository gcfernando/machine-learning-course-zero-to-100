<!-- node-id: 34.4.1; role: section -->
# Split Conformal Prediction
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → [34.4 Predictive Uncertainty Methods](README.md#predictive-uncertainty-methods) → 34.4.1 Split Conformal Prediction

<!-- unit-reading-map -->

**In this unit**

[1. Split Conformal Prediction](#lesson-34-4-1-part-1) · [2. Split Conformal Prediction](#lesson-34-4-1-part-2) · [3. What assumption needs scrutiny before using split conformal coverage on future calls?](#lesson-34-4-1-part-3) · [Practice and answers](#lesson-34-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 11 of 13 in this chapter**
> 📍 Course step 527 of 579 · Current lesson 34.4.1
>
> **[Next → 34.4.2 Model-Based Approaches](02-model-based-approaches.md#model-based-approaches)**
>
> [← Previous · 34.4 Predictive Uncertainty Methods](README.md#predictive-uncertainty-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-4-1)

<!-- learning-navigation: end 34.4.1 top -->

</details>

<a id="lesson-34-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 34.4.1 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-34-4-1-step-1"></a>

## 1. Introduction: build intuition

Which calibration residual supplies the finite-sample cutoff?

Split conformal prediction needs a held-out calibration set and an exchangeability assumption. In the worked program, start with <code>alpha</code> at <code>0.4</code>. Follow that value to the result in step 5.

<a id="lesson-34-4-1-step-2"></a>

## 2. What it is and why it matters

Four held-out absolute residuals are 1,2,2,4. Sort them and use the one-based rank ceil((n+1)(1-alpha)). When the rank exceeds n, a finite cutoff cannot provide the requested split-conformal construction. Keep the unbounded value in this case.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-4-1-step-3"></a>

## 3. When and where to use it

Use split conformal calibration with an untouched calibration set and a credible exchangeability assumption.

<a id="lesson-34-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 34.4.1 / Steps 4–5 · Split Conformal Prediction</strong></p>

<a id="lesson-34-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![alpha = 0.4 gives 2.](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-1.png)

Follow the input into the calculation. Under exchangeability the guarantee is marginal across the population, with no automatic guarantee for a particular input or subgroup.

<a id="lesson-34-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 34.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>alpha</code> | <code>0.4</code> |
| Line 3 · <code>scores</code> | <code>[1, 2, 2, 4]</code> |
| Line 4 · <code>rank</code> | <code>3</code> |
| Terminal · final line | <code>2</code> |

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/examples/34-4-1.py`. [Open the script](examples/34-4-1.py).

```python
alpha = 0.4
import math
scores=[1,2,2,4]
rank=math.ceil((len(scores)+1)*(1-alpha))
print(scores[rank-1] if rank<=len(scores) else float('inf'))
```

Expected output

```text
2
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

<a id="lesson-34-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 34.4.1 / Steps 6–7 · What assumption needs scrutiny before using split conformal coverage on future calls?</strong></p>

<a id="lesson-34-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

Split conformal prediction needs a held-out calibration set and an exchangeability assumption. Customer and time dependencies require scrutiny here.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Customer and time dependencies require scrutiny here.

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

<a id="quiz-34-4-1"></a>

## Practical quiz

> [!TIP]
> Change `alpha` to `0.2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-4-1.md) · [Fresh retry](practice/34-4-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-34-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Split conformal prediction needs a held-out calibration set and an exchangeability assumption. Customer and time dependencies require scrutiny here.

**Check your understanding.** What assumption needs scrutiny before using split conformal coverage on future calls?

**Try it.** Where should the residuals used for split-conformal calibration come from?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-4-1)

**Continue.** [34.4.2 · Model-Based Approaches](02-model-based-approaches.md#model-based-approaches). Differences between fitted models can reveal sensitivity. The spread between nine candidate errors is not automatically a calibrated prediction interval.

<!-- learning-navigation: start 34.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 11 of 13 in this chapter**
> 📍 Course step 527 of 579 · Current lesson 34.4.1
>
> **[Next → 34.4.2 Model-Based Approaches](02-model-based-approaches.md#model-based-approaches)**
>
> [← Previous · 34.4 Predictive Uncertainty Methods](README.md#predictive-uncertainty-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-4-1)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-1.png)

<!-- learning-navigation: end 34.4.1 bottom -->
