<!-- node-id: 6.2.2; role: section -->
# Match a data issue to a checked action

**By the end of this unit, you can choose a type-specific action for a missing or inconsistent value.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [6 Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) → [6.2 Understanding Data Types](README.md#give-each-field-a-meaning-before-converting-it) → 6.2.2 Data Types, Common Issues, and Preprocessing Techniques

**Before you begin.** [1.2.2 · Filter a DataFrame and preserve row identity](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/02-pandas-and-polars.md#select-rows-from-a-named-table) · [5.1.1 · Understand the use case and its baseline](../../05-problem-framing-and-data-collection/01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job)

**Build on the parent lesson.** [6.2 · Understanding Data Types](README.md#give-each-field-a-meaning-before-converting-it) introduces how to choose an operation that respects what a column means.

**Before you start.** Exploring a dataset means counting, comparing or drawing its observed values before choosing a model. Keep the identity of each original row. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Match a data issue to a checked action](#lesson-6-2-2-part-1) · [2. Work it out · Choose a type-specific action for a missing or inconsistent value](#lesson-6-2-2-part-2) · [3. Model and app · Should a blank count and a negative count receive the same cleaning action?](#lesson-6-2-2-part-3) · [Practice and answers](#lesson-6-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 6.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 6 of 10 in this chapter**
> 📍 Course step 98 of 579 · Current lesson 6.2.2
>
> **[Next → 6.3 Inspect one distribution at a time](../03-univariate-analysis/README.md#inspect-one-distribution-at-a-time)**
>
> [← Previous · 6.2.1 Choose a plot that matches the kind of value](01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-2-2)

<!-- learning-navigation: end 6.2.2 top -->

</details>

<a id="lesson-6-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 6.2.2 / Steps 1–3 · Match a data issue to a checked action</strong></p>

<a id="lesson-6-2-2-step-1"></a>

## 1. Introduction: build intuition

Should you turn every blank into zero?

Separate invalid, repeated, unusual and unmeasured records so that each gets a justified treatment.

<a id="lesson-6-2-2-step-2"></a>

## 2. What it is and why it matters

The training distance has one blank. A missing route length differs from a genuine zero-length route.

Before applying a transformation, record what a valid value means. Keep the raw table. Numeric fields can need a training-fitted replacement or scale, categories a spelling rule and encoder, text a tokenizer, dates a format/timezone rule, and nested records a schema. Images need channel and resolution checks. Audio needs sampling-rate and duration checks. Video needs frame-time consistency.

**In the shared project.** Exploring data means inspecting examples, counts, distributions and relationships before drawing conclusions. A distribution tells you which values occur and how often.

<a id="lesson-6-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use exploration to discover questions on development data. Use a fresh evaluation group to check claims chosen through exploration.

Match the action to the defect: review identity for duplicates, validate ranges for impossible values and handle missing measurements separately.

<a id="lesson-6-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 6.2.2 / Steps 4–5 · Work it out · Choose a type-specific action for a missing or inconsistent value</strong></p>

<a id="lesson-6-2-2-step-4"></a>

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

![Match a data issue to a checked action. Large integers can lose precision when converted to floating point.](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.2.png)

Large integers can lose precision when converted to floating point. Preserve identifiers as text and choose an adequate numerical dtype for quantities. Geospatial values need valid latitude/longitude ranges and the intended coordinate reference system. Text normalization can change meaning, so keep the task in view. Grayscale conversion is justified only when color carries no required signal. Fit any imputation, scaling, target encoding or learned representation on the permitted training partition within each fold. A deterministic schema validation checks a declared rule and can be applied before learning. The [type/action reference](type-actions.md) lists the full chapter table.

<a id="lesson-6-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A missing route length gives no measurement. Use this case to choose a type-specific action for a missing or inconsistent value.

**Worked reasoning.** A route length of zero is a measurement. Preserve the difference before choosing a replacement.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 6.2.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>missing by field {&#x27;items&#x27;: 0, &#x27;distance_km&#x27;: 1, &#x27;channel&#x27;: 0, &#x27;late&#x27;: 0}</code> |

</details>

**Run the miniature calculation.**

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/02-understanding-data-types/examples/6.2.2.py`. The [complete script](examples/6.2.2.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
missing=data[["items","distance_km","channel","late"]].isna().sum()
print("missing by field",missing.to_dict())
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(missing.index,missing,color="#42777c")
ax.set(ylabel="Missing training values",ylim=(0,2),title="A blank requires a field policy")
```

Expected output

```text
missing by field {'items': 0, 'distance_km': 1, 'channel': 0, 'late': 0}
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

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

<a id="lesson-6-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 6.2.2 / Steps 6–7 · Model and app · Should a blank count and a negative count receive the same cleaning action?</strong></p>

<a id="lesson-6-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

Blank is allowed and later imputed. A negative count violates the contract and is quarantined.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-6-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Separate invalid, repeated, unusual and unmeasured records so that each gets a justified treatment.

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

<a id="quiz-6-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A raw count is blank, a product ID is '0004' and a route length is -2 km. Decide which need a declared missing policy, preservation or review. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.2.2.md) · [Fresh retry](practice/6.2.2.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-6-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Separate invalid, repeated, unusual and unmeasured records so that each gets a justified treatment.

**Check your understanding.** Should a blank count and a negative count receive the same cleaning action?

**Try it.** A replayed event and an unparseable date arrive together. What two actions should appear in the audit?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-6-2-2)

**You’re ready to continue when you can choose a type-specific action for a missing or inconsistent value** on the closing exercise and explain how you checked your answer.

**Next unit.** [6.3 · Univariate Analysis](../03-univariate-analysis/README.md#inspect-one-distribution-at-a-time). There you will describe one variable using its distribution and a typical value.

<!-- learning-navigation: start 6.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 6 of 10 in this chapter**
> 📍 Course step 98 of 579 · Current lesson 6.2.2
>
> **[Next → 6.3 Inspect one distribution at a time](../03-univariate-analysis/README.md#inspect-one-distribution-at-a-time)**
>
> [← Previous · 6.2.1 Choose a plot that matches the kind of value](01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-2-2)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.2.png)

<!-- learning-navigation: end 6.2.2 bottom -->
