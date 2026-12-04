<!-- node-id: 40.3.2; role: section -->
# Run and check one complete cleaning job

**By the end of this unit, you can verify repeatability by comparing cleaned records and their audit trail.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [40 Clean Your First Dataset](../README.md#clean-your-first-dataset) → [40.3 Use the Same Rules on Later Orders](README.md#use-the-same-rules-on-later-orders) → 40.3.2 Run and Check One Complete Cleaning Job

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [40.3 · Use the Same Rules on Later Orders](README.md#use-the-same-rules-on-later-orders) introduces how to apply the saved cleaning rules when a later valid value exceeds the training maximum.

**Before you start.** Raw records are the values as delivered. A cleaning contract records what to accept, transform or quarantine and any replacements learned from training. [Revisit 7.1.1 · Identifying Missing Values](../../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information).

<!-- unit-reading-map -->

**In this unit**

[1. Run and check one complete cleaning job](#lesson-40-3-2-part-1) · [2. Work it out · Verify repeatability by comparing cleaned records and their audit trail](#lesson-40-3-2-part-2) · [3. Model and app · Which three counts should reconcile with the source record count?](#lesson-40-3-2-part-3) · [Practice and answers](#lesson-40-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 9 of 12 in this chapter**
> 📍 Course step 576 of 579 · Current lesson 40.3.2
>
> **[Next → 40.3.3 Check what an importer changes](03-check-what-an-importer-changes.md#check-what-an-importer-changes)**
>
> [← Previous · 40.3.1 Apply the saved contract without fitting again](01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.3.2)

<!-- learning-navigation: end 40.3.2 top -->

</details>

<a id="lesson-40-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 40.3.2 / Steps 1–3 · Run and check one complete cleaning job</strong></p>

<a id="lesson-40-3-2-step-1"></a>

## 1. Introduction: build intuition

Which three counts should reconcile with the source record count?

Reconcile accepted, duplicated and quarantined counts against the number of input rows before using the cleaned table.

<a id="lesson-40-3-2-step-2"></a>

## 2. What it is and why it matters

What decision should you make about these records?

Run fit on the training file first and apply on the later file second using the commands below. A003 becomes standard with count 4 and filled True. Repeated A002 appears once in clean output and once in duplicate audit. B002 becomes unknown with count 4 and its raw Drone spelling in audit. Review output includes warnings for accepted rows, so audit length alone is not quarantine count.

**In the shared project.** A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

<a id="lesson-40-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Preserve a raw copy and an audit trail. Reuse learned quantities on later records unless intentionally training a new version.

Run the entire job on a bounded fixture when checking that parsing, fitting and auditing work together.

<a id="lesson-40-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 40.3.2 / Steps 4–5 · Work it out · Verify repeatability by comparing cleaned records and their audit trail</strong></p>

<a id="lesson-40-3-2-step-4"></a>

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

![Run and check one complete cleaning job. Raw equals 7; Accepted equals 5; Duplicate equals 1; Quarantined equals 1.](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.2.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

<a id="lesson-40-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Run the same input under the same saved rules twice. Use this case to verify repeatability by comparing cleaned records and their audit trail.

**Worked reasoning.** Compare record identity, cleaned values and reasons for exclusions. Matching totals alone could hide a swapped record.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 40.3.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>5 [&#x27;duplicate&#x27;, &#x27;invalid_count&#x27;]</code> |

</details>

**Run the miniature calculation.**

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
from cleaning import read_rows, fit, apply
rows = read_rows('data/cleaning/train-orders.csv')
contract = fit(rows)
clean, audit = apply(rows, contract)
print(len(clean), [r['reason'] for r in audit])
```

```powershell
python examples/cleaning/40.3.2.py
```

Expected output

```text
5 ['duplicate', 'invalid_count']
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

<a id="lesson-40-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 40.3.2 / Steps 6–7 · Model and app · Which three counts should reconcile with the source record count?</strong></p>

<a id="lesson-40-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

Reconcile accepted, duplicated and quarantined counts against the number of input rows before using the cleaned table.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Reconcile accepted, duplicated and quarantined counts against the number of input rows before using the cleaned table.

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

<a id="quiz-40.3.2"></a>
**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Run the documented commands. Then run apply on a nonexistent file. Read the error, restore the correct path and rerun. Identify the expected summary for the later file.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.3.2.md) · [Fresh retry](practice/40.3.2.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Complete job commands

```powershell
python cleaning.py fit data/cleaning/train-orders.csv --output outputs/train
python cleaning.py apply data/cleaning/evaluation-orders.csv --output outputs/evaluation
python check_cleaning.py
```

The commands write outputs/train-clean.csv, outputs/train-review.csv, outputs/evaluation-clean.csv, outputs/evaluation-review.csv and outputs/cleaning-contract.json. Clean fields are order_id, normalized service, integer items, filled and high. True means the flag applies. Review rows keep raw fields and a reason.

<a id="lesson-40-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Reconcile accepted, duplicated and quarantined counts against the number of input rows before using the cleaned table.

**Check your understanding.** Which three counts should reconcile with the source record count?

**Try it.** Which artifacts would you compare after running the whole cleaning job twice on identical input?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-40-3-2)

**You’re ready to continue when you can verify repeatability by comparing cleaned records and their audit trail** on the closing exercise and explain how you checked your answer.

**Next unit.** [40.3.3 · Check What an Importer Changes](03-check-what-an-importer-changes.md#check-what-an-importer-changes). There you will detect a type conversion that destroys a meaningful source value.

<!-- learning-navigation: start 40.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 9 of 12 in this chapter**
> 📍 Course step 576 of 579 · Current lesson 40.3.2
>
> **[Next → 40.3.3 Check what an importer changes](03-check-what-an-importer-changes.md#check-what-an-importer-changes)**
>
> [← Previous · 40.3.1 Apply the saved contract without fitting again](01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.3.2)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.2.png)

<!-- learning-navigation: end 40.3.2 bottom -->
