<!-- node-id: 7.3; role: topic -->
# Normalize units before comparing values

**By the end of this unit, you can standardize representations without changing what the original values mean.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → 7.3 Fixing Inconsistent Data

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 7.3.1 | Section | [Decode a date from the supplier's contract](01-standardizing-formats.md#decode-a-date-from-the-suppliers-contract) |
| 7.3.2 | Section | [Constrain a spelling repair](02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair) |
| 7.3.3 | Section | [Check values together](03-validating-data.md#check-values-together) |

**Build on the parent lesson.** [7 · Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) introduces how to choose how to handle a replay, a missing count and an invalid count.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Normalize units before comparing values](#lesson-7-3-part-1) · [2. Work it out · Standardize representations without changing what the original values mean](#lesson-7-3-part-2) · [3. Model and app · What is the unit of the gap between January 1 and January 11 in the lab?](#lesson-7-3-part-3) · [Practice and answers](#lesson-7-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 13 of 33 in this chapter**
> 📍 Course step 115 of 579 · Current lesson 7.3
>
> **[Next → 7.3.1 Decode a date from the supplier's contract](01-standardizing-formats.md#decode-a-date-from-the-suppliers-contract)**
>
> [← Previous · 7.2.2 Use a similarity match as a review candidate](../02-removing-duplicates/02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-3)

<!-- learning-navigation: end 7.3 top -->

</details>

<a id="lesson-7-3-part-1"></a>

<p class="lesson-band"><strong>Topic 7.3 / Steps 1–3 · Normalize units before comparing values</strong></p>

<a id="lesson-7-3-step-1"></a>

## 1. Introduction: build intuition

Two channel labels differ only by a documented spelling variation. What is the unit of the gap between January 1 and January 11 in the lab?

Bring time fields into one declared unit and timezone before subtracting them.

<a id="lesson-7-3-step-2"></a>

## 2. What it is and why it matters

A crate reported as 2 kg and another as 750 g cannot be averaged as 2 and 750. Convert both to kilograms with the source unit beside the value. Unknown units should fail validation.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Normalize measurement units before comparing ranges or building numerical features.

<a id="lesson-7-3-part-2"></a>

<p class="lesson-band"><strong>Topic 7.3 / Steps 4–5 · Work it out · Standardize representations without changing what the original values mean</strong></p>

<a id="lesson-7-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

<a id="lesson-7-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two channel labels differ only by a documented spelling variation. Use this case to standardize representations without changing what the original values mean.

**Worked reasoning.** Preserve the originals and apply a declared normalization so later readers can trace the change.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>original</code> | <code>[[2, &#x27;kg&#x27;], [750, &#x27;g&#x27;]]</code> |
| Line 2 · <code>factors</code> | <code>{&#x27;kg&#x27;: 1, &#x27;g&#x27;: 0.001}</code> |
| Terminal · final line | <code>[2, 0.75]</code> |

</details>

**Run the miniature calculation.**

![2 kg = 2 kg; 750 g = 0.75 kg](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/examples/7-3.py`. [Open the script](examples/7-3.py).

```python
original = [(2,'kg'),(750,'g')]
factors = {'kg':1,'g':0.001}
print([value*factors[unit] for value,unit in original])
```

Expected output

```text
[2, 0.75]
```



**Formatting problems.** Two strings such as “2 kg” and “2000 g” represent the same mass. Parse magnitude and unit, convert to a canonical value and retain the original string for audit. Removing unit letters without conversion would change the measurement.

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-7-3-part-3"></a>

<p class="lesson-band"><strong>Topic 7.3 / Steps 6–7 · Model and app · What is the unit of the gap between January 1 and January 11 in the lab?</strong></p>

<a id="lesson-7-3-step-6"></a>

## 6. Show how to apply the concept to a model

Ten days. The separate duration field is in seconds and describes a different interval.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Bring time fields into one declared unit and timezone before subtracting them.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-7-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Convert 500 g and 3 kg; compute their mean in kg.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-3.md) · [Fresh retry](practice/7-3.md)

Continue when you can give both the result and the reason for the action.

- [7.3.1 Standardizing Formats](01-standardizing-formats.md)
- [7.3.2 Fixing Typos and Spelling Variations](02-fixing-typos-and-spelling-variations.md)
- [7.3.3 Validating Data](03-validating-data.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Bring time fields into one declared unit and timezone before subtracting them.

**Check your understanding.** What is the unit of the gap between January 1 and January 11 in the lab?

**Try it.** A supplier reports duration as two minutes while the shared file uses seconds. What value belongs in a duration comparison?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-3)

**You’re ready to continue when you can standardize representations without changing what the original values mean** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.3.1 · Standardizing Formats](01-standardizing-formats.md#decode-a-date-from-the-suppliers-contract). There you will apply an explicit format rule to equivalent input values.

<!-- learning-navigation: start 7.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 13 of 33 in this chapter**
> 📍 Course step 115 of 579 · Current lesson 7.3
>
> **[Next → 7.3.1 Decode a date from the supplier's contract](01-standardizing-formats.md#decode-a-date-from-the-suppliers-contract)**
>
> [← Previous · 7.2.2 Use a similarity match as a review candidate](../02-removing-duplicates/02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3.png)

<!-- learning-navigation: end 7.3 bottom -->
