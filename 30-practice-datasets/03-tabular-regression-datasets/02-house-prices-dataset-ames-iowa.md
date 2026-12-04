<!-- node-id: 30.3.2; role: section -->
# House Prices Dataset (Ames, Iowa)
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → [30.3 Tabular Regression Datasets](README.md#tabular-regression-datasets) → 30.3.2 House Prices Dataset (Ames, Iowa)

<!-- unit-reading-map -->

**In this unit**

[1. House Prices Dataset (Ames, Iowa)](#lesson-30-3-2-part-1) · [2. House Prices Dataset (Ames, Iowa)](#lesson-30-3-2-part-2) · [3. When would a random row split misrepresent a housing evaluation?](#lesson-30-3-2-part-3) · [Practice and answers](#lesson-30-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 12 of 22 in this chapter**
> 📍 Course step 476 of 579 · Current lesson 30.3.2
>
> **[Next → 30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing)**
>
> [← Previous · 30.3.1 Salary and Experience Dataset](01-salary-and-experience-dataset.md#salary-and-experience-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-3-2)

<!-- learning-navigation: end 30.3.2 top -->

</details>

<a id="lesson-30-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 30.3.2 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-30-3-2-step-1"></a>

## 1. Introduction: build intuition

Does a price model transport to a new neighborhood?

House measurements from related places or periods may require grouped evaluation. In the worked program, start with <code>predicted</code> at <code>[190, 220]</code>. Follow that value to the result in step 5.

<a id="lesson-30-3-2-step-2"></a>

## 2. What it is and why it matters

For an Ames-style project, housing prices are measured at sale time. Freeze property features available at prediction. Keep later sales for forward evaluation and compare neighborhoods when assessing transfer. On small samples report median or mean absolute error alongside counts.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-3-2-step-3"></a>

## 3. When and where to use it

Define the valuation moment before selecting fields for a housing-price prediction.

<a id="lesson-30-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 30.3.2 / Steps 4–5 · House Prices Dataset (Ames, Iowa)</strong></p>

<a id="lesson-30-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![predicted = [190, 220] gives 5.0 thousands.](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-2.png)

Follow the input into the calculation. The fixture uses invented prices. Distinct neighborhoods may have different support and sale patterns.

<a id="lesson-30-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 30.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>predicted</code> | <code>[190, 220]</code> |
| Line 2 · <code>actual</code> | <code>[200, 220]</code> |
| Terminal · final line | <code>5.0 thousands</code> |

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/03-tabular-regression-datasets/examples/30-3-2.py`. [Open the script](examples/30-3-2.py).

```python
predicted = [190, 220]
actual=[200,220]
print(sum(abs(a-p) for a,p in zip(actual,predicted))/2,'thousands')
```

Expected output

```text
5.0 thousands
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

<a id="lesson-30-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 30.3.2 / Steps 6–7 · When would a random row split misrepresent a housing evaluation?</strong></p>

<a id="lesson-30-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

House measurements from related places or periods may require grouped evaluation. Repeated customer calls provide an analogous dependency to inspect.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Repeated customer calls provide an analogous dependency to inspect.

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

<a id="quiz-30-3-2"></a>

## Practical quiz

> [!TIP]
> Change `predicted` to `[200, 200]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-3-2.md) · [Fresh retry](practice/30-3-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-30-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** House measurements from related places or periods may require grouped evaluation. Repeated customer calls provide an analogous dependency to inspect.

**Check your understanding.** When would a random row split misrepresent a housing evaluation?

**Try it.** A house sale’s closing price is the target. What timing question applies to features recorded during closing?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-3-2)

**Continue.** [30.3.3 · Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing). Changing housing datasets changes provenance, population and target. Record those changes before comparing results with a prior benchmark.

<!-- learning-navigation: start 30.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 12 of 22 in this chapter**
> 📍 Course step 476 of 579 · Current lesson 30.3.2
>
> **[Next → 30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing)**
>
> [← Previous · 30.3.1 Salary and Experience Dataset](01-salary-and-experience-dataset.md#salary-and-experience-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-3-2)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/03-tabular-regression-datasets/figures/30-3-2.png)

<!-- learning-navigation: end 30.3.2 bottom -->
