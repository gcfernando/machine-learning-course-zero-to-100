<!-- node-id: 40.3.3; role: section -->
# Check what an importer changes

**By the end of this unit, you can detect a type conversion that destroys a meaningful source value.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [40 Clean Your First Dataset](../README.md#clean-your-first-dataset) → [40.3 Use the Same Rules on Later Orders](README.md#use-the-same-rules-on-later-orders) → 40.3.3 Check What an Importer Changes

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [40.3 · Use the Same Rules on Later Orders](README.md#use-the-same-rules-on-later-orders) introduces how to apply the saved cleaning rules when a later valid value exceeds the training maximum.

**Before you start.** Raw records are the values as delivered. A cleaning contract records what to accept, transform or quarantine and any replacements learned from training. [Revisit 7.1.1 · Identifying Missing Values](../../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information).

<!-- unit-reading-map -->

**In this unit**

[1. Check what an importer changes](#lesson-40-3-3-part-1) · [2. Work it out · Detect a type conversion that destroys a meaningful source value](#lesson-40-3-3-part-2) · [3. Model and app · What prediction could change if an importer turns a blank string into zero?](#lesson-40-3-3-part-3) · [Practice and answers](#lesson-40-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 10 of 12 in this chapter**
> 📍 Course step 577 of 579 · Current lesson 40.3.3
>
> **[Next → 40.4 Try one without copying the walkthrough](../04-try-one-without-copying-the-walkthrough/README.md#try-one-without-copying-the-walkthrough)**
>
> [← Previous · 40.3.2 Run and check one complete cleaning job](02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.3.3)

<!-- learning-navigation: end 40.3.3 top -->

</details>

<a id="lesson-40-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 40.3.3 / Steps 1–3 · Check what an importer changes</strong></p>

<a id="lesson-40-3-3-step-1"></a>

## 1. Introduction: build intuition

What prediction could change if an importer turns a blank string into zero?

Inspect how the importer represents an empty cell.

<a id="lesson-40-3-3-step-2"></a>

## 2. What it is and why it matters

What decision should you make about these records?

An ID is text even when it contains digits. Preserve 00123 and NA literally. eu-v1 means day first and decimal comma. 02/03/2026 becomes 2026-03-02. 1,25 becomes 1.25. An empty amount stays missing. Unknown format and impossible 31 February go to review. A comma inside quotes belongs to one field.

**In the shared project.** A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

<a id="lesson-40-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Preserve a raw copy and an audit trail. Reuse learned quantities on later records unless intentionally training a new version.

Compare raw text with imported fields when a parser makes automatic type or missing-value decisions.

<a id="lesson-40-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 40.3.3 / Steps 4–5 · Work it out · Detect a type conversion that destroys a meaningful source value</strong></p>

<a id="lesson-40-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

**Miniature example.**

![Check what an importer changes. Raw imports equals 4; Accepted equals 2; Review equals 2.](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.3.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

<a id="lesson-40-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Read the literal region NA as raw text before import. Use this case to detect a type conversion that destroys a meaningful source value.

**Worked reasoning.** If the parsed table shows a blank instead, inspect the importer’s missing-value policy and preserve the original token.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 40.3.3.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>00123 1,25 NA</code> |

</details>

**Run the miniature calculation.**

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
import csv
with open('data/cleaning/import-records.csv', newline='') as stream:
    rows = list(csv.DictReader(stream))
print(rows[0]['id'], rows[0]['amount'], rows[0]['region'])
```

```powershell
python examples/cleaning/40.3.3.py
```

Expected output

```text
00123 1,25 NA
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<details markdown="1"><summary>Shared project comparison · missing</summary>

**Hand check on the call records.** Count the known training inputs: 96 − 8 = 88. Sort those 88 and average the two middle entries, both 3. Replace an unknown count with that saved 3. Preserve a recorded zero as zero.

From the course folder run `python projects/pre-call/course_cases.py missing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (missing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `stored_replacement` = `3.0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from statistics import median
    known = [r["prior_contacts"] for r in train if r["prior_contacts"] is not None]
    print(len(known), median(known))

</details>

<a id="lesson-40-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 40.3.3 / Steps 6–7 · Model and app · What prediction could change if an importer turns a blank string into zero?</strong></p>

<a id="lesson-40-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

Inspect how the importer represents an empty cell. Converting it to zero would change both the median calculation and the displayed probability.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Converting it to zero would change both the median calculation and the displayed probability.

Leave the count empty in the form. It becomes JSON null and the backend substitutes the frozen training median. Typing zero deliberately tests a different request.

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

<a id="quiz-40.3.3"></a>
**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A declared us-v1 source uses month-first dates and decimal points. Convert ID 0007, date 03/04/2026, amount 2.50 and region NA. Explain how the declared format determines the date.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.3.3.md) · [Fresh retry](practice/40.3.3.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

<a id="lesson-40-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Inspect how the importer represents an empty cell. Converting it to zero would change both the median calculation and the displayed probability.

**Check your understanding.** What prediction could change if an importer turns a blank string into zero?

**Try it.** A CSV importer silently interprets a literal identifier as missing. How could you detect the conversion?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-40-3-3)

**You’re ready to continue when you can detect a type conversion that destroys a meaningful source value** on the closing exercise and explain how you checked your answer.

**Next unit.** [40.4 · Try One Without Copying the Walkthrough](../04-try-one-without-copying-the-walkthrough/README.md#try-one-without-copying-the-walkthrough). There you will design a fresh input that checks a cleaning rule independently of the walkthrough.

<!-- learning-navigation: start 40.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 10 of 12 in this chapter**
> 📍 Course step 577 of 579 · Current lesson 40.3.3
>
> **[Next → 40.4 Try one without copying the walkthrough](../04-try-one-without-copying-the-walkthrough/README.md#try-one-without-copying-the-walkthrough)**
>
> [← Previous · 40.3.2 Run and check one complete cleaning job](02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.3.3)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.3.png)

<!-- learning-navigation: end 40.3.3 bottom -->
