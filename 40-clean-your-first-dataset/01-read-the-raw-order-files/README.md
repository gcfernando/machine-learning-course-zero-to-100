<!-- node-id: 40.1; role: topic -->
# Read the raw order files

**By the end of this unit, you can read a raw order table without changing its identifiers or missing values.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [40 Clean Your First Dataset](../README.md#clean-your-first-dataset) → 40.1 Read the Raw Order Files

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 40.1.1 | Section | [See what each row represents](01-see-what-each-row-represents.md#see-what-each-row-represents) |

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [40 · Clean Your First Dataset](../README.md#clean-your-first-dataset) introduces how to account for every input record when cleaning a messy dataset.

**Before you start.** Raw records are the values as delivered. A cleaning contract records what to accept, transform or quarantine and any replacements learned from training. [Revisit 7.1.1 · Identifying Missing Values](../../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information).

<!-- unit-reading-map -->

**In this unit**

[1. Read the raw order files](#lesson-40-1-part-1) · [2. Work it out · Read a raw order table without changing its identifiers or missing values](#lesson-40-1-part-2) · [3. Model and app · Which four unusual records should you locate before cleaning?](#lesson-40-1-part-3) · [Practice and answers](#lesson-40-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 2 of 12 in this chapter**
> 📍 Course step 569 of 579 · Current lesson 40.1
>
> **[Next → 40.1.1 See what each row represents](01-see-what-each-row-represents.md#see-what-each-row-represents)**
>
> [← Previous · 40 Clean your first dataset](../README.md#clean-your-first-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.1)

<!-- learning-navigation: end 40.1 top -->

</details>

<a id="lesson-40-1-part-1"></a>

<p class="lesson-band"><strong>Topic 40.1 / Steps 1–3 · Read the raw order files</strong></p>

<a id="lesson-40-1-step-1"></a>

## 1. Introduction: build intuition

Which four unusual records should you locate before cleaning?

Start by opening the raw CSV and locating the two repeated deliveries and the two invalid events at its end.

<a id="lesson-40-1-step-2"></a>

## 2. What it is and why it matters

What decision should you make about these records?

Count the records before changing them. A row is one order report. The first line names the columns. Seven training rows and three later rows give ten reports. The repeated A002 still counts as a raw report.

**In the shared project.** A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

<a id="lesson-40-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Preserve a raw copy and an audit trail. Reuse learned quantities on later records unless intentionally training a new version.

Inspect raw text and source identities before choosing parsing rules for an order file.

<a id="lesson-40-1-part-2"></a>

<p class="lesson-band"><strong>Topic 40.1 / Steps 4–5 · Work it out · Read a raw order table without changing its identifiers or missing values</strong></p>

<a id="lesson-40-1-step-4"></a>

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

![Read the raw order files. Training reports equals 7; Later reports equals 3.](../../assets/figures/40-clean-your-first-dataset/01-read-the-raw-order-files/figures/40.1.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

<a id="lesson-40-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Inspect one row’s ID, count and source text together. Use this case to read a raw order table without changing its identifiers or missing values.

**Worked reasoning.** Preserve the blank as observed so you can explain any later replacement.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 40.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>7</code> |

</details>

**Run the miniature calculation.**

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
import csv
with open('data/cleaning/train-orders.csv', newline='') as stream:
    rows = list(csv.DictReader(stream))
print(len(rows))
```

```powershell
python examples/cleaning/40.1.py
```

Expected output

```text
7
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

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

<a id="lesson-40-1-part-3"></a>

<p class="lesson-band"><strong>Topic 40.1 / Steps 6–7 · Model and app · Which four unusual records should you locate before cleaning?</strong></p>

<a id="lesson-40-1-step-6"></a>

## 6. Show how to apply the concept to a model

Start by opening the raw CSV and locating the two repeated deliveries and the two invalid events at its end.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Start by opening the raw CSV and locating the two repeated deliveries and the two invalid events at its end.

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

<a id="quiz-40.1"></a>
**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A separate file has one header and six data lines. How many records does it contain? Explain why the header does not count.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.1.md) · [Fresh retry](practice/40.1.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Sections

- [40.1.1](01-see-what-each-row-represents.md)

<a id="lesson-40-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Start by opening the raw CSV and locating the two repeated deliveries and the two invalid events at its end.

**Check your understanding.** Which four unusual records should you locate before cleaning?

**Try it.** Before cleaning an order table, why inspect the raw identifier, count and a blank cell together?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-40-1)

**You’re ready to continue when you can read a raw order table without changing its identifiers or missing values** on the closing exercise and explain how you checked your answer.

**Next unit.** [40.1.1 · See What Each Row Represents](01-see-what-each-row-represents.md#see-what-each-row-represents). There you will distinguish equal item counts from duplicate events.

<!-- learning-navigation: start 40.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 2 of 12 in this chapter**
> 📍 Course step 569 of 579 · Current lesson 40.1
>
> **[Next → 40.1.1 See what each row represents](01-see-what-each-row-represents.md#see-what-each-row-represents)**
>
> [← Previous · 40 Clean your first dataset](../README.md#clean-your-first-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.1)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/01-read-the-raw-order-files/figures/40.1.png)

<!-- learning-navigation: end 40.1 bottom -->
