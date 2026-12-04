<!-- node-id: 30.6; role: topic -->
# Data Cleaning Practice Datasets
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → 30.6 Data Cleaning Practice Datasets

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 30.6.1 | Section | [Google Play Store Apps Dataset](01-google-play-store-apps-dataset.md#google-play-store-apps-dataset) |

<!-- unit-reading-map -->

**In this unit**

[1. Data Cleaning Practice Datasets](#lesson-30-6-part-1) · [2. Data Cleaning Practice Datasets](#lesson-30-6-part-2) · [3. How can you account for deliberate damage in a cleaning dataset?](#lesson-30-6-part-3) · [Practice and answers](#lesson-30-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 20 of 22 in this chapter**
> 📍 Course step 484 of 579 · Current lesson 30.6
>
> **[Next → 30.6.1 Google Play Store Apps Dataset](01-google-play-store-apps-dataset.md#google-play-store-apps-dataset)**
>
> [← Previous · 30.5.1 Customer Segmentation Dataset](../05-unsupervised-learning-datasets/01-customer-segmentation-dataset.md#customer-segmentation-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-6)

<!-- learning-navigation: end 30.6 top -->

</details>

<a id="lesson-30-6-part-1"></a>

<p class="lesson-band"><strong>Topic 30.6 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-30-6-step-1"></a>

## 1. Introduction: build intuition

How should an importer account for invalid rows?

Start with a raw file and reconcile each cleaning decision. In the worked program, start with <code>counts</code> at <code>[7, 5, 1, 1]</code>. Follow that value to the result in step 5.

<a id="lesson-30-6-step-2"></a>

## 2. What it is and why it matters

Separate accepted, duplicate and quarantined inputs by their stable IDs and original row numbers. Their counts should reconcile to the raw total. An omitted reason makes correction and replay harder. Fit cleaning rules only on permitted training data.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-6-step-3"></a>

## 3. When and where to use it

Use dirty fixtures to test how a cleaning policy handles replay, unknown and invalid fields.

<a id="lesson-30-6-part-2"></a>

<p class="lesson-band"><strong>Topic 30.6 / Steps 4–5 · Data Cleaning Practice Datasets</strong></p>

<a id="lesson-30-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| malformed-1 | yesterday | blank | phone | 2025-01-11 |
| malformed-2 | 2025-01-01 | -3 | phone | 2025-01-11 |

The first event appears twice with the same ID. The last two records violate different field rules.

![The audit reconciles all incoming records](../../assets/figures/pre-call/intake.png)

*The audit reconciles all incoming records.*

**Miniature example.**

![counts = [7, 5, 1, 1] gives True.](../../assets/figures/30-practice-datasets/06-data-cleaning-practice-datasets/figures/30-6.png)

Follow the input into the calculation. A balanced count is necessary. Also trace example IDs to ensure the correct records entered each bucket.

<a id="lesson-30-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 30.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>counts</code> | <code>[7, 5, 1, 1]</code> |
| Line 2 · <code>raw</code> | <code>7</code> |
| Line 2 · <code>rejected</code> | <code>1</code> |
| Terminal · final line | <code>True</code> |

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/06-data-cleaning-practice-datasets/examples/30-6.py`. [Open the script](examples/30-6.py).

```python
counts = [7, 5, 1, 1]
raw,accepted,duplicates,rejected=counts
print(raw==accepted+duplicates+rejected)
```

Expected output

```text
True
```

<details markdown="1"><summary>Shared project comparison · intake</summary>

**Hand check on the call records.** Keep one copy of the replay. Put the unparseable date and negative count in the rejection report. Reconcile all 388 source rows as 384 accepted + 2 replays + 2 rejected.

From the course folder run `python projects/pre-call/course_cases.py intake`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (intake)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `disposition` = `{"accepted": 384, "duplicate": 2, "quarantine": 2}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from collections import Counter
    from contract import clean
    from orientation import read_calls
    accepted, audit, rejected = clean(read_calls())
    print(len(accepted), Counter(row["status"] for row in audit), len(rejected))

</details>

<a id="lesson-30-6-part-3"></a>

<p class="lesson-band"><strong>Topic 30.6 / Steps 6–7 · How can you account for deliberate damage in a cleaning dataset?</strong></p>

<a id="lesson-30-6-step-6"></a>

## 6. Show how to apply the concept to a model

Start with a raw file and reconcile each cleaning decision. This makes deliberate damage in a teaching dataset observable.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

This makes deliberate damage in a teaching dataset observable.

The form submits one new opportunity. Offline deduplication uses event IDs in the source file; the scoring form needs only its two inputs.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-30-6"></a>

## Practical quiz

> [!TIP]
> Change `counts` to `[7, 6, 0, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-6.md) · [Fresh retry](practice/30-6.md). Move on when you can justify your output on a new case.

- [30.6.1 Google Play Store Apps Dataset](01-google-play-store-apps-dataset.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-30-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Start with a raw file and reconcile each cleaning decision. This makes deliberate damage in a teaching dataset observable.

**Check your understanding.** How can you account for deliberate damage in a cleaning dataset?

**Try it.** A cleaning practice file has known blanks and repeated identifiers. What should a reproducible result contain besides a cleaned CSV?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-6)

**Continue.** [30.6.1 · Google Play Store Apps Dataset](01-google-play-store-apps-dataset.md#google-play-store-apps-dataset). Distinguish an absent value from a recorded zero before converting either app-store fields or contact counts to numbers.

<!-- learning-navigation: start 30.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 20 of 22 in this chapter**
> 📍 Course step 484 of 579 · Current lesson 30.6
>
> **[Next → 30.6.1 Google Play Store Apps Dataset](01-google-play-store-apps-dataset.md#google-play-store-apps-dataset)**
>
> [← Previous · 30.5.1 Customer Segmentation Dataset](../05-unsupervised-learning-datasets/01-customer-segmentation-dataset.md#customer-segmentation-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-6)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/06-data-cleaning-practice-datasets/figures/30-6.png)

<!-- learning-navigation: end 30.6 bottom -->
