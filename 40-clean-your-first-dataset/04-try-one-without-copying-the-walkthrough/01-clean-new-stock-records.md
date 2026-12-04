<!-- node-id: 40.4.1; role: section -->
# Clean new stock records

**By the end of this unit, you can transfer a training-fitted cleaning rule to a fresh stock file.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [40 Clean Your First Dataset](../README.md#clean-your-first-dataset) → [40.4 Try One Without Copying the Walkthrough](README.md#try-one-without-copying-the-walkthrough) → 40.4.1 Clean New Stock Records

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [40.4 · Try One Without Copying the Walkthrough](README.md#try-one-without-copying-the-walkthrough) introduces how to design a fresh input that checks a cleaning rule independently of the walkthrough.

**Before you start.** Raw records are the values as delivered. A cleaning contract records what to accept, transform or quarantine and any replacements learned from training. [Revisit 7.1.1 · Identifying Missing Values](../../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information).

<!-- unit-reading-map -->

**In this unit**

[1. Clean new stock records](#lesson-40-4-1-part-1) · [2. Work it out · Transfer a training-fitted cleaning rule to a fresh stock file](#lesson-40-4-1-part-2) · [3. Model and app · What distinguishes a repeated delivery of a stock record from another transaction on the same item?](#lesson-40-4-1-part-3) · [Practice and answers](#lesson-40-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 12 of 12 in this chapter**
> 📍 Course step 579 of 579 · Current lesson 40.4.1
>
> **[Finish → Course completion](../../docs/course-complete.md)**
>
> [← Previous · 40.4 Try one without copying the walkthrough](README.md#try-one-without-copying-the-walkthrough)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.4.1)

<!-- learning-navigation: end 40.4.1 top -->

</details>

<a id="lesson-40-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 40.4.1 / Steps 1–3 · Clean new stock records</strong></p>

<a id="lesson-40-4-1-step-1"></a>

## 1. Introduction: build intuition

For accepted training counts 1, 4 and 8, the median is four. What distinguishes a repeated delivery of a stock record from another transaction on the same item?

Transfer the difference between entity ID and event ID to stock records.

<a id="lesson-40-4-1-step-2"></a>

## 2. What it is and why it matters

What decision should you make about these records?

One stock item can share a quantity with another and still be a separate record. Keep the identity when deciding duplicates. Write your own outputs including quantity_filled, high flag and original warehouse spelling. For a separate worked example, an approved count of 35 is above a review limit of 20. A flag asks for investigation. The original observation stays available.

**In the shared project.** A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

<a id="lesson-40-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Preserve a raw copy and an audit trail. Reuse learned quantities on later records unless intentionally training a new version.

Preserve valid unusual stock quantities and record the reason for every imputation, rejection and flag.

<a id="lesson-40-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 40.4.1 / Steps 4–5 · Work it out · Transfer a training-fitted cleaning rule to a fresh stock file</strong></p>

<a id="lesson-40-4-1-step-4"></a>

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

![Clean new stock records. Practice replacement equals 4; Practice later quantity equals 35.](../../assets/figures/40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/figures/40.4.1.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

<a id="lesson-40-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For accepted training counts 1, 4 and 8, the median is four. Use this case to transfer a training-fitted cleaning rule to a fresh stock file.

**Worked reasoning.** A later blank becomes four. A later valid 80 stays 80 and can be flagged for inspection.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 40.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>replacement</code> | <code>4</code> |
| Line 2 · <code>later</code> | <code>{&#x27;stock_id&#x27;: &#x27;DEMO&#x27;, &#x27;warehouse&#x27;: &#x27;south&#x27;, &#x27;quantity&#x27;: 35}</code> |
| Terminal · final line | <code>True 4</code> |

</details>

**Run the miniature calculation.**

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
replacement = 4
later = {'stock_id': 'DEMO', 'warehouse': 'south', 'quantity': 35}
print(later['quantity'] > 20, replacement)
```

```powershell
python examples/cleaning/40.4.1.py
```

Expected output

```text
True 4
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

<a id="lesson-40-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 40.4.1 / Steps 6–7 · Model and app · What distinguishes a repeated delivery of a stock record from another transaction on the same item?</strong></p>

<a id="lesson-40-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

Transfer the difference between entity ID and event ID to stock records. Two transactions on one item need not be duplicates.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Two transactions on one item need not be duplicates.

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

<a id="quiz-40.4.1"></a>
**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Submit a table with all accepted stock IDs, quantities and flags, a review table with reasons, and the saved replacement. Explain why T1 remains. Read [stock training rows](../../data/cleaning/stock-train.csv) and [later rows](../../data/cleaning/stock-later.csv). Use whole nonnegative counts, north and south as known warehouses, and a high flag above 20. Store the training median before opening later rows. Keep original spellings in an audit. Blank quantities use the saved median.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.4.1.md) · [Fresh retry](practice/40.4.1.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Check your independent stock attempt

After writing your own accepted and review tables, run the supplied [stock program](../../stock.py) from the course folder. The first command learns from training only. The second applies that saved file. The third checks later outputs and confirms the saved replacement stayed unchanged.

```powershell
python stock.py fit data/cleaning/stock-train.csv --output outputs/stock-training
python stock.py apply data/cleaning/stock-later.csv --output outputs/stock-later
python stock.py check
```

Open outputs/stock-training-clean.csv, outputs/stock-training-review.csv, outputs/stock-later-clean.csv and outputs/stock-later-review.csv in a text editor. Their header tells you which field is a quantity, filled flag, high flag or reason. The later review file preserves the original warehouse spelling. Compare your attempted tables with those files, then use the separate worked answer for exact expected rows. If the file cannot be found, return to the folder containing stock.py and repeat the command. If the header fails, restore stock_id,warehouse,quantity. Continue when your decision, reason and frozen-contract check agree.

## Decide whether two similar rows are duplicates

After you fit the stock contract, open the [extra stock records](../../data/cleaning/stock-boundaries.csv). Two rows share the same warehouse and quantity. Write down their IDs and decide if either should be removed. Count accepted and rejected rows before testing. Run this from the course folder:

```powershell
python stock.py apply data/cleaning/stock-boundaries.csv --output outputs/stock-boundaries
```

<details><summary><strong>Worked answer</strong></summary>

X1 and X2 both have 99 units at the north warehouse. Distinct IDs identify two records. Keep both and flag their valid high quantities. X6 has a recorded zero. X7 has a blank filled from the training contract with five. Four records are accepted. X3 has a negative count, X4 has a fractional count and X5 contains text; all three enter review. Compare both output CSVs with your table.
</details>

<a id="lesson-40-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Transfer the difference between entity ID and event ID to stock records. Two transactions on one item need not be duplicates.

**Check your understanding.** What distinguishes a repeated delivery of a stock record from another transaction on the same item?

**Try it.** For a new training stock file with accepted measured counts 2, 7 and 11, how would you handle a later blank and an unusually large but permitted 88?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-40-4-1)

**You’re ready to continue when you can transfer a training-fitted cleaning rule to a fresh stock file** on the closing exercise and explain how you checked your answer.

**Finish the route.** [Course completion and capstone choices](../../docs/course-complete.md). Use a fresh file to demonstrate the same rule independently.

<!-- learning-navigation: start 40.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 12 of 12 in this chapter**
> 📍 Course step 579 of 579 · Current lesson 40.4.1
>
> **[Finish → Course completion](../../docs/course-complete.md)**
>
> [← Previous · 40.4 Try one without copying the walkthrough](README.md#try-one-without-copying-the-walkthrough)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.4.1)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/figures/40.4.1.png)

<!-- learning-navigation: end 40.4.1 bottom -->
