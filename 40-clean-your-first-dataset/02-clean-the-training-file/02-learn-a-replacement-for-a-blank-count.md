<!-- node-id: 40.2.2; role: section -->
# Learn a replacement for a blank count

**By the end of this unit, you can calculate a median replacement from accepted measured training counts.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [40 Clean Your First Dataset](../README.md#clean-your-first-dataset) → [40.2 Clean the Training File](README.md#clean-the-training-file) → 40.2.2 Learn a Replacement for a Blank Count

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [40.2 · Clean the Training File](README.md#clean-the-training-file) introduces how to separate fixed cleaning rules from quantities learned on training records.

**Before you start.** Raw records are the values as delivered. A cleaning contract records what to accept, transform or quarantine and any replacements learned from training. [Revisit 7.1.1 · Identifying Missing Values](../../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information).

<!-- unit-reading-map -->

**In this unit**

[1. Learn a replacement for a blank count](#lesson-40-2-2-part-1) · [2. Work it out · Calculate a median replacement from accepted measured training counts](#lesson-40-2-2-part-2) · [3. Model and app · Which stored number lets the service process an unknown count?](#lesson-40-2-2-part-3) · [Practice and answers](#lesson-40-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 6 of 12 in this chapter**
> 📍 Course step 573 of 579 · Current lesson 40.2.2
>
> **[Next → 40.3 Use the same rules on later orders](../03-use-the-same-rules-on-later-orders/README.md#use-the-same-rules-on-later-orders)**
>
> [← Previous · 40.2.1 Agree on rules for text counts and duplicates](01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.2.2)

<!-- learning-navigation: end 40.2.2 top -->

</details>

<a id="lesson-40-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 40.2.2 / Steps 1–3 · Learn a replacement for a blank count</strong></p>

<a id="lesson-40-2-2-step-1"></a>

## 1. Introduction: build intuition

Sort an illustrative training list 2, 4 and 9. Which stored number lets the service process an unknown count?

Calculate the median from known training counts and save it.

<a id="lesson-40-2-2-step-2"></a>

## 2. What it is and why it matters

What decision should you make about these records?

Recorded accepted training counts are 2, 4, 40, 4. Sorting gives 2, 4, 4, 40. The two middle counts are 4 and 4. Add them to get 8 then divide by two to get 4. This middle value is the median. Fill A003 with 4 and retain a filled flag. Later records cannot change this training choice.

**In the shared project.** A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

<a id="lesson-40-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Preserve a raw copy and an audit trail. Reuse learned quantities on later records unless intentionally training a new version.

Use observed eligible training counts to learn a replacement and store it for later files.

<a id="lesson-40-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 40.2.2 / Steps 4–5 · Work it out · Calculate a median replacement from accepted measured training counts</strong></p>

<a id="lesson-40-2-2-step-4"></a>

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

![Learn a replacement for a blank count. First equals 2; Middle left equals 4; Middle right equals 4; Last equals 40.](../../assets/figures/40-clean-your-first-dataset/02-clean-the-training-file/figures/40.2.2.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

<a id="lesson-40-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Sort an illustrative training list 2, 4 and 9. Use this case to calculate a median replacement from accepted measured training counts.

**Worked reasoning.** The middle value is four. A later blank can receive four without using later values to recalculate it.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 40.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>counts</code> | <code>[2, 4, 40, 4]</code> |
| Terminal · final line | <code>4.0</code> |

</details>

**Run the miniature calculation.**

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
from statistics import median
counts = [2, 4, 40, 4]
print(sorted(counts))
print(median(counts))
```

```powershell
python examples/cleaning/40.2.2.py
```

Expected output

```text
[2, 4, 4, 40]
4.0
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

<a id="lesson-40-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 40.2.2 / Steps 6–7 · Model and app · Which stored number lets the service process an unknown count?</strong></p>

<a id="lesson-40-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

Three earlier contacts. This is the median of the 88 known training counts. The server reuses the saved value even if a later cohort’s median differs.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A missing value at prediction time reuses the saved replacement.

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

<a id="quiz-40.2.2"></a>
**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Training recorded counts are 2, 6, 8. A later count is 100. Find the training replacement and fill a later blank. Explain which rows you used.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.2.2.md) · [Fresh retry](practice/40.2.2.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

<a id="lesson-40-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Calculate the median from known training counts and save it. A missing value at prediction time reuses the saved replacement.

**Check your understanding.** Which stored number lets the service process an unknown count?

**Try it.** For observed training stock counts 3, 5 and 9, what should fill an accepted blank? May a later count of 99 alter it?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-40-2-2)

**You’re ready to continue when you can calculate a median replacement from accepted measured training counts** on the closing exercise and explain how you checked your answer.

**Next unit.** [40.3 · Use the Same Rules on Later Orders](../03-use-the-same-rules-on-later-orders/README.md#use-the-same-rules-on-later-orders). There you will apply the saved cleaning rules when a later valid value exceeds the training maximum.

<!-- learning-navigation: start 40.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 6 of 12 in this chapter**
> 📍 Course step 573 of 579 · Current lesson 40.2.2
>
> **[Next → 40.3 Use the same rules on later orders](../03-use-the-same-rules-on-later-orders/README.md#use-the-same-rules-on-later-orders)**
>
> [← Previous · 40.2.1 Agree on rules for text counts and duplicates](01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.2.2)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/02-clean-the-training-file/figures/40.2.2.png)

<!-- learning-navigation: end 40.2.2 bottom -->
