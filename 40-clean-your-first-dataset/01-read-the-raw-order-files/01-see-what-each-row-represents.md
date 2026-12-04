<!-- node-id: 40.1.1; role: section -->
# See what each row represents

**By the end of this unit, you can distinguish equal item counts from duplicate events.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [40 Clean Your First Dataset](../README.md#clean-your-first-dataset) → [40.1 Read the Raw Order Files](README.md#read-the-raw-order-files) → 40.1.1 See What Each Row Represents

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [40.1 · Read the Raw Order Files](README.md#read-the-raw-order-files) introduces how to read a raw order table without changing its identifiers or missing values.

**Before you start.** Raw records are the values as delivered. A cleaning contract records what to accept, transform or quarantine and any replacements learned from training. [Revisit 7.1.1 · Identifying Missing Values](../../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information).

<!-- unit-reading-map -->

**In this unit**

[1. See what each row represents](#lesson-40-1-1-part-1) · [2. Work it out · Distinguish equal item counts from duplicate events](#lesson-40-1-1-part-2) · [3. Model and app · Why is a repeated customer ID insufficient evidence of a duplicate?](#lesson-40-1-1-part-3) · [Practice and answers](#lesson-40-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 3 of 12 in this chapter**
> 📍 Course step 570 of 579 · Current lesson 40.1.1
>
> **[Next → 40.2 Clean the training file](../02-clean-the-training-file/README.md#clean-the-training-file)**
>
> [← Previous · 40.1 Read the raw order files](README.md#read-the-raw-order-files)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.1.1)

<!-- learning-navigation: end 40.1.1 top -->

</details>

<a id="lesson-40-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 40.1.1 / Steps 1–3 · See what each row represents</strong></p>

<a id="lesson-40-1-1-step-1"></a>

## 1. Introduction: build intuition

Two stores each report eight units. Why is a repeated customer ID insufficient evidence of a duplicate?

A row represents an opportunity rather than a unique customer.

<a id="lesson-40-1-1-step-2"></a>

## 2. What it is and why it matters

What decision should you make about these records?

Follow A003. Its service says STD and its final field is blank. Blank means no count was recorded. Counting zero items would be a different observation. Keep raw copies so each decision can be checked.

**In the shared project.** A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

<a id="lesson-40-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Preserve a raw copy and an audit trail. Reuse learned quantities on later records unless intentionally training a new version.

Define one stock or delivery observation before deciding which rows can be aggregated or removed.

<a id="lesson-40-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 40.1.1 / Steps 4–5 · Work it out · Distinguish equal item counts from duplicate events</strong></p>

<a id="lesson-40-1-1-step-4"></a>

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

![A003 has a blank, not recorded item count and missing flag: 1. A blank is distinct from an observed zero.](../../assets/figures/40-clean-your-first-dataset/01-read-the-raw-order-files/figures/40.1.1.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

<a id="lesson-40-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two stores each report eight units. Use this case to distinguish equal item counts from duplicate events.

**Worked reasoning.** Equal measurements do not identify a repeated delivery. Compare event keys and source history before dropping a row.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 40.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>row</code> | <code>{&#x27;order_id&#x27;: &#x27;A003&#x27;, &#x27;service&#x27;: &#x27;STD&#x27;, &#x27;items&#x27;: &#x27;&#x27;}</code> |
| Terminal · final line | <code>A003 &#x27;&#x27;</code> |

</details>

**Run the miniature calculation.**

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
import csv
with open('data/cleaning/train-orders.csv', newline='') as stream:
    rows = list(csv.DictReader(stream))
row = rows[3]
print(row['order_id'], repr(row['items']))
```

```powershell
python examples/cleaning/40.1.1.py
```

Expected output

```text
A003 ''
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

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

<a id="lesson-40-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 40.1.1 / Steps 6–7 · Model and app · Why is a repeated customer ID insufficient evidence of a duplicate?</strong></p>

<a id="lesson-40-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

A row represents an opportunity rather than a unique customer. Keep repeated real events while removing repeated delivery of the same event.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Keep repeated real events while removing repeated delivery of the same event.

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

<a id="quiz-40.1.1"></a>
**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> An order X1 has an empty final field. Write what is known and what is missing. Should it become zero immediately?

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.1.1.md) · [Fresh retry](practice/40.1.1.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

<a id="lesson-40-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A row represents an opportunity rather than a unique customer. Keep repeated real events while removing repeated delivery of the same event.

**Check your understanding.** Why is a repeated customer ID insufficient evidence of a duplicate?

**Try it.** Two stores each report eight items. What evidence would you need before calling one observation a duplicate?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-40-1-1)

**You’re ready to continue when you can distinguish equal item counts from duplicate events** on the closing exercise and explain how you checked your answer.

**Next unit.** [40.2 · Clean the Training File](../02-clean-the-training-file/README.md#clean-the-training-file). There you will separate fixed cleaning rules from quantities learned on training records.

<!-- learning-navigation: start 40.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 3 of 12 in this chapter**
> 📍 Course step 570 of 579 · Current lesson 40.1.1
>
> **[Next → 40.2 Clean the training file](../02-clean-the-training-file/README.md#clean-the-training-file)**
>
> [← Previous · 40.1 Read the raw order files](README.md#read-the-raw-order-files)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.1.1)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/01-read-the-raw-order-files/figures/40.1.1.png)

<!-- learning-navigation: end 40.1.1 bottom -->
