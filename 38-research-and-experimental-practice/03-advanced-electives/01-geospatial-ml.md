<!-- node-id: 38.3.1; role: section -->
# Geospatial ML

**By the end of this unit, you can choose held-out areas when nearby geographic observations share conditions.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [38 Research and Experimental Practice](../README.md#research-and-experimental-practice) → [38.3 Advanced Electives](README.md#advanced-electives) → 38.3.1 Geospatial ML

**Build on the parent lesson.** [38.3 · Advanced Electives](README.md#advanced-electives) introduces how to decide whether a specialization has an appropriate observation and a testable objective.

**Before you start.** A protocol states in advance what you will compare and how. An independent result comes from evidence that did not select the original finding. [Revisit 15.6.1 · Selection Principles](../../15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/01-selection-principles.md#selection-principles).

<!-- unit-reading-map -->

**In this unit**

[1. Geospatial ML](#lesson-38-3-1-part-1) · [2. Work it out · Choose held-out areas when nearby geographic observations share conditions](#lesson-38-3-1-part-2) · [3. Model and app · Which information would be required to construct a geographic holdout?](#lesson-38-3-1-part-3) · [Practice and answers](#lesson-38-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 38.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 7 of 9 in this chapter**
> 📍 Course step 555 of 579 · Current lesson 38.3.1
>
> **[Next → 38.3.2 Scientific ML](02-scientific-ml.md#scientific-ml)**
>
> [← Previous · 38.3 Advanced Electives](README.md#advanced-electives)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-3-1)

<!-- learning-navigation: end 38.3.1 top -->

</details>

<a id="lesson-38-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 38.3.1 / Steps 1–3 · Geospatial ML</strong></p>

<a id="lesson-38-3-1-step-1"></a>

## 1. Introduction: build intuition

Split neighboring locations at random and almost identical environments can appear on both sides. How far is an unobserved location from the training region?

A spatial split needs locations and a definition of a held-out region.

<a id="lesson-38-3-1-step-2"></a>

## 2. What it is and why it matters

Use metres in a local projected coordinate system. Training sensors lie on an east-west line at 0 and 1000 metres. Measure the nearest distance for a test site. A large gap warns that the prediction extrapolates across space. Latitude and longitude require an appropriate distance calculation.

**In the shared project.** An experiment fixes a question, comparison, measurement and evaluation procedure. A replication repeats a declared procedure. An ablation examines what changes when one component is removed under controlled conditions.

<a id="lesson-38-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use controlled comparisons for a research claim. When multiple things change, describe the result as a combined change until you can isolate its cause.

Use spatially separated evaluation when nearby sites are correlated and the claim concerns new regions.

<a id="lesson-38-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 38.3.1 / Steps 4–5 · Work it out · Choose held-out areas when nearby geographic observations share conditions</strong></p>

<a id="lesson-38-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![test_m = 200 gives 200 metres.](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-1.png)

Follow the input into the calculation. Check coordinates and units before a nearest-neighbor spatial join. Use blocked validation to estimate error for a new region.

<a id="lesson-38-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Split neighboring locations at random and almost identical environments can appear on both sides. Use this case to choose held-out areas when nearby geographic observations share conditions.

**Worked reasoning.** Hold out appropriate regions to test transfer to new places.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 38.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>test_m</code> | <code>200</code> |
| Terminal · final line | <code>200 metres</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 38-research-and-experimental-practice/03-advanced-electives/examples/38-3-1.py`. [Open the script](examples/38-3-1.py).

```python
test_m = 200
print(min(abs(test_m-train) for train in [0,1000]),'metres')
```

Expected output

```text
200 metres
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

<a id="lesson-38-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 38.3.1 / Steps 6–7 · Model and app · Which information would be required to construct a geographic holdout?</strong></p>

<a id="lesson-38-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

A spatial split needs locations and a definition of a held-out region. Our call rows provide customer and time boundaries only.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-38-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Our call rows provide customer and time boundaries only.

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

<a id="quiz-38-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `test_m` to `1000`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-3-1.md) · [Fresh retry](practice/38-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-38-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A spatial split needs locations and a definition of a held-out region. Our call rows provide customer and time boundaries only.

**Check your understanding.** Which information would be required to construct a geographic holdout?

**Try it.** Nearby customer locations could share conditions. Why might random row splitting overstate geospatial generalization?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-38-3-1)

**You’re ready to continue when you can choose held-out areas when nearby geographic observations share conditions** on the closing exercise and explain how you checked your answer.

**Next unit.** [38.3.2 · Scientific ML](02-scientific-ml.md#scientific-ml). There you will express a scientific prediction with units and a physical reference check.

<!-- learning-navigation: start 38.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 7 of 9 in this chapter**
> 📍 Course step 555 of 579 · Current lesson 38.3.1
>
> **[Next → 38.3.2 Scientific ML](02-scientific-ml.md#scientific-ml)**
>
> [← Previous · 38.3 Advanced Electives](README.md#advanced-electives)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-3-1)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-1.png)

<!-- learning-navigation: end 38.3.1 bottom -->
