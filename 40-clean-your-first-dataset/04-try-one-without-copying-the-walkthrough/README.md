<!-- node-id: 40.4; role: topic -->
# Try one without copying the walkthrough

**By the end of this unit, you can design a fresh input that checks a cleaning rule independently of the walkthrough.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [40 Clean Your First Dataset](../README.md#clean-your-first-dataset) → 40.4 Try One Without Copying the Walkthrough

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 40.4.1 | Section | [Clean new stock records](01-clean-new-stock-records.md#clean-new-stock-records) |

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [40 · Clean Your First Dataset](../README.md#clean-your-first-dataset) introduces how to account for every input record when cleaning a messy dataset.

**Before you start.** Raw records are the values as delivered. A cleaning contract records what to accept, transform or quarantine and any replacements learned from training. [Revisit 7.1.1 · Identifying Missing Values](../../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information).

<!-- unit-reading-map -->

**In this unit**

[1. Try one without copying the walkthrough](#lesson-40-4-part-1) · [2. Work it out · Design a fresh input that checks a cleaning rule independently of the walkthrough](#lesson-40-4-part-2) · [3. Model and app · How can you show an invalid value was rejected before scoring?](#lesson-40-4-part-3) · [Practice and answers](#lesson-40-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 11 of 12 in this chapter**
> 📍 Course step 578 of 579 · Current lesson 40.4
>
> **[Next → 40.4.1 Clean new stock records](01-clean-new-stock-records.md#clean-new-stock-records)**
>
> [← Previous · 40.3.3 Check what an importer changes](../03-use-the-same-rules-on-later-orders/03-check-what-an-importer-changes.md#check-what-an-importer-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.4)

<!-- learning-navigation: end 40.4 top -->

</details>

<a id="lesson-40-4-part-1"></a>

<p class="lesson-band"><strong>Topic 40.4 / Steps 1–3 · Try one without copying the walkthrough</strong></p>

<a id="lesson-40-4-step-1"></a>

## 1. Introduction: build intuition

Choose a new training median and a later batch containing a blank. How can you show an invalid value was rejected before scoring?

Practice with one valid and one deliberately invalid request.

<a id="lesson-40-4-step-2"></a>

## 2. What it is and why it matters

What decision should you make about these records?

Transfer means using an idea in a changed situation. Read stock-train.csv and stock-later.csv. A stock row has stock_id, warehouse and quantity. The stock files supply new quantities. Determine their replacement yourself. Try the task before opening its answer. The supplied stock.py translates the stock headers into the same validated contract. Attempt the decisions yourself before using its self-check below.

**In the shared project.** A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

<a id="lesson-40-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Preserve a raw copy and an audit trail. Reuse learned quantities on later records unless intentionally training a new version.

Use a changed fixture to test whether the cleaning procedure generalizes beyond the walkthrough.

<a id="lesson-40-4-part-2"></a>

<p class="lesson-band"><strong>Topic 40.4 / Steps 4–5 · Work it out · Design a fresh input that checks a cleaning rule independently of the walkthrough</strong></p>

<a id="lesson-40-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Try one without copying the walkthrough. Practice count 1 equals 2; Practice count 2 equals 4; Practice count 3 equals 8.](../../assets/figures/40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/figures/40.4.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

<a id="lesson-40-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Choose a new training median and a later batch containing a blank. Use this case to design a fresh input that checks a cleaning rule independently of the walkthrough.

**Worked reasoning.** Predict its replacement on paper before running the cleaner.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 40.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>counts</code> | <code>[2, 4, 8]</code> |
| Terminal · final line | <code>4</code> |

</details>

**Run the miniature calculation.**

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
counts = [2, 4, 8]
print(sorted(counts)[1])
```

```powershell
python examples/cleaning/40.4.py
```

Expected output

```text
4
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<details markdown="1"><summary>Shared project comparison · schema</summary>

**Hand check on the call records.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

</details>

<a id="lesson-40-4-part-3"></a>

<p class="lesson-band"><strong>Topic 40.4 / Steps 6–7 · Model and app · How can you show an invalid value was rejected before scoring?</strong></p>

<a id="lesson-40-4-step-6"></a>

## 6. Show how to apply the concept to a model

Practice with one valid and one deliberately invalid request. Explain why the latter returns an error before a model is reached.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Explain why the latter returns an error before a model is reached.

First submit the valid request. A negative count is stopped by the form; sending it directly to the API produces a validation error before scoring.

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

<a id="quiz-40.4"></a>
**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Clean both supplied stock files. Account for all reports. Preserve the separate similar records, new warehouse and valid later quantity 99. Prove the later file cannot change the stored replacement. Read [stock training rows](../../data/cleaning/stock-train.csv) and [later rows](../../data/cleaning/stock-later.csv). Use whole nonnegative counts, north and south as known warehouses, and a high flag above 20. Store the training median before opening later rows. Keep original spellings in an audit. Blank quantities use the saved median.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.4.md) · [Fresh retry](practice/40.4.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Sections

- [40.4.1](01-clean-new-stock-records.md)

## Check your independent stock attempt

After writing your own accepted and review tables, run the supplied [stock program](../../stock.py) from the course folder. The first command learns from training only. The second applies that saved file. The third checks later outputs and confirms the saved replacement stayed unchanged.

```powershell
python stock.py fit data/cleaning/stock-train.csv --output outputs/stock-training
python stock.py apply data/cleaning/stock-later.csv --output outputs/stock-later
python stock.py check
```

Open outputs/stock-training-clean.csv, outputs/stock-training-review.csv, outputs/stock-later-clean.csv and outputs/stock-later-review.csv in a text editor. Their header tells you which field is a quantity, filled flag, high flag or reason. The later review file preserves the original warehouse spelling. Compare your attempted tables with those files, then use the separate worked answer for exact expected rows. If the file cannot be found, return to the folder containing stock.py and repeat the command. If the header fails, restore stock_id,warehouse,quantity. Continue when your decision, reason and frozen-contract check agree.

<a id="lesson-40-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Practice with one valid and one deliberately invalid request. Explain why the latter returns an error before a model is reached.

**Check your understanding.** How can you show an invalid value was rejected before scoring?

**Try it.** You can reproduce the stock walkthrough. What fresh test would show that you understand the rule beyond memorizing its output?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-40-4)

**You’re ready to continue when you can design a fresh input that checks a cleaning rule independently of the walkthrough** on the closing exercise and explain how you checked your answer.

**Next unit.** [40.4.1 · Clean New Stock Records](01-clean-new-stock-records.md#clean-new-stock-records). There you will transfer a training-fitted cleaning rule to a fresh stock file.

<!-- learning-navigation: start 40.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 11 of 12 in this chapter**
> 📍 Course step 578 of 579 · Current lesson 40.4
>
> **[Next → 40.4.1 Clean new stock records](01-clean-new-stock-records.md#clean-new-stock-records)**
>
> [← Previous · 40.3.3 Check what an importer changes](../03-use-the-same-rules-on-later-orders/03-check-what-an-importer-changes.md#check-what-an-importer-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.4)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/figures/40.4.png)

<!-- learning-navigation: end 40.4 bottom -->
