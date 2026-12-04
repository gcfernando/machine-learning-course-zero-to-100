<!-- node-id: 7.3.1; role: section -->
# Decode a date from the supplier's contract

**By the end of this unit, you can apply an explicit format rule to equivalent input values.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.3 Fixing Inconsistent Data](README.md#normalize-units-before-comparing-values) → 7.3.1 Standardizing Formats

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 7.3.1.1 | Subsection | [Protect identifiers and literal codes](01-standardizing-formats.md#protect-identifiers-and-literal-codes) |

**Build on the parent lesson.** [7.3 · Fixing Inconsistent Data](README.md#normalize-units-before-comparing-values) introduces how to standardize representations without changing what the original values mean.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Decode a date from the supplier's contract](#lesson-7-3-1-part-1) · [2. Work it out · Apply an explicit format rule to equivalent input values](#lesson-7-3-1-part-2) · [3. Model and app · Why does the raw value “yesterday” fail this fixture’s rule?](#lesson-7-3-1-part-3) · [Practice and answers](#lesson-7-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 14 of 33 in this chapter**
> 📍 Course step 116 of 579 · Current lesson 7.3.1
>
> **[Next → 7.3.1.1 Protect identifiers and literal codes](#protect-identifiers-and-literal-codes)**
>
> [← Previous · 7.3 Normalize units before comparing values](README.md#normalize-units-before-comparing-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-3-1)

<!-- learning-navigation: end 7.3.1 top -->

</details>

<a id="lesson-7-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 7.3.1 / Steps 1–3 · Decode a date from the supplier&#x27;s contract</strong></p>

<a id="lesson-7-3-1-step-1"></a>

## 1. Introduction: build intuition

Why does the raw value “yesterday” fail this fixture’s rule?

Use the source’s documented date representation before deriving elapsed time.

<a id="lesson-7-3-1-step-2"></a>

## 2. What it is and why it matters

A day-first manifest writes 03/04/2025 for April 3. A month-first manifest can use the same text for March 4. Parse with the declared source format and retain the original. Impossible dates require review.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Use the supplier’s declared date convention. An ambiguous date cannot support a reliable chronological split.

<a id="lesson-7-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 7.3.1 / Steps 4–5 · Work it out · Apply an explicit format rule to equivalent input values</strong></p>

<a id="lesson-7-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

<a id="lesson-7-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A date written 03/04 has two plausible meanings. Use this case to apply an explicit format rule to equivalent input values.

**Worked reasoning.** Determine the source convention before converting it. A standardized wrong date still gives the wrong day.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.3.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>2025-04-03</code> |
| Terminal · final line | <code>2025-03-04</code> |

</details>

**Run the miniature calculation.**

![Day first: April 3; Month first: March 4](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/examples/7-3-1.py`. [Open the script](examples/7-3-1.py).

```python
from datetime import datetime
raw = '03/04/2025'
for fmt in ['%d/%m/%Y','%m/%d/%Y']:
    print(datetime.strptime(raw,fmt).date())
```

Expected output

```text
2025-04-03
2025-03-04
```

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

<a id="lesson-7-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 7.3.1 / Steps 6–7 · Model and app · Why does the raw value “yesterday” fail this fixture’s rule?</strong></p>

<a id="lesson-7-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Its meaning depends on when it is read and it is not the required timestamp. Keep the reject reason for review.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use the source’s documented date representation before deriving elapsed time.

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

<a id="quiz-7-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Parse 05/06/2025 as day-first. What if you lack any source format?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-3-1.md) · [Fresh retry](practice/7-3-1.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use the source’s documented date representation before deriving elapsed time.

**Check your understanding.** Why does the raw value “yesterday” fail this fixture’s rule?

**Try it.** A source writes 03/04/2025 without specifying its date convention. Can you safely use it in a chronological split?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-3-1)

**You’re ready to continue when you can apply an explicit format rule to equivalent input values** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.3.1.1 · Import Values That Look Like Numbers or Dates](01-standardizing-formats.md#protect-identifiers-and-literal-codes). There you will protect identifiers and other text that resembles numbers during import.

<!-- learning-navigation: start 7.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 14 of 33 in this chapter**
> 📍 Course step 116 of 579 · Current lesson 7.3.1
>
> **[Next → 7.3.1.1 Protect identifiers and literal codes](#protect-identifiers-and-literal-codes)**
>
> [← Previous · 7.3 Normalize units before comparing values](README.md#normalize-units-before-comparing-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-3-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-1.png)

<!-- learning-navigation: end 7.3.1 bottom -->
<!-- node-id: 7.3.1.1; role: subsection -->
## Protect identifiers and literal codes

**By the end of this unit, you can protect identifiers and other text that resembles numbers during import.**

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.3 Fixing Inconsistent Data](README.md#normalize-units-before-comparing-values) → [7.3.1 Standardizing Formats](01-standardizing-formats.md#decode-a-date-from-the-suppliers-contract) → 7.3.1.1 Import Values That Look Like Numbers or Dates

**Build on the parent lesson.** [7.3.1 · Standardizing Formats](01-standardizing-formats.md#decode-a-date-from-the-suppliers-contract) introduces how to apply an explicit format rule to equivalent input values.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Protect identifiers and literal codes](#lesson-7-3-1-1-part-1) · [2. Work it out · Protect identifiers and other text that resembles numbers during import](#lesson-7-3-1-1-part-2) · [3. Model and app · What would be lost by converting the customer or call ID into a number?](#lesson-7-3-1-1-part-3) · [Practice and answers](#lesson-7-3-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.3.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 15 of 33 in this chapter**
> 📍 Course step 117 of 579 · Current lesson 7.3.1.1
>
> **[Next → 7.3.2 Constrain a spelling repair](02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair)**
>
> [← Previous · 7.3.1 Decode a date from the supplier's contract](#decode-a-date-from-the-suppliers-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-3-1-1)

<!-- learning-navigation: end 7.3.1.1 top -->

</details>

<a id="lesson-7-3-1-1-part-1"></a>

<p class="lesson-band"><strong>Subsection 7.3.1.1 / Steps 1–3 · Protect identifiers and literal codes</strong></p>

<a id="lesson-7-3-1-1-step-1"></a>

### 1. Introduction: build intuition

Would 0017 and 17 still be distinguishable after conversion to integers?

Keep literal identifiers and category names as text while parsing numeric columns under their own rules.

<a id="lesson-7-3-1-1-step-2"></a>

### 2. What it is and why it matters

One supplier's ID 00123 includes significant leading zeros. Its region NA is a valid label, its amount 1,25 uses a decimal comma, and only blank amount means missing. Specify the delimiter and quoting rules before conversion. Log raw values and reasons alongside parsed fields. Run the independent Chapter 40 importer to check four source records and its two rejects.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-3-1-1-step-3"></a>

### 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Read IDs and reserved tokens as text where their spelling carries meaning.

<a id="lesson-7-3-1-1-part-2"></a>

<p class="lesson-band"><strong>Subsection 7.3.1.1 / Steps 4–5 · Work it out · Protect identifiers and other text that resembles numbers during import</strong></p>

<a id="lesson-7-3-1-1-step-4"></a>

### 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

<a id="lesson-7-3-1-1-step-5"></a>

### 5. Show how to fix or correctly handle the problem

**Try this before running code.** Would 0017 and 17 still be distinguishable after conversion to integers?

**Worked reasoning.** No. Keep an identifier as text if its leading zeros carry meaning.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.3.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>raw</code> | <code>{&#x27;id&#x27;: &#x27;00123&#x27;, &#x27;region&#x27;: &#x27;NA&#x27;, &#x27;amount&#x27;: &#x27;1,25&#x27;}</code> |
| Terminal · final line | <code>123</code> |

</details>

**Run the miniature calculation.**

![ID: 00123; Region: NA; Amount: 1.25](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-1-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/examples/7-3-1-1.py`. [Open the script](examples/7-3-1-1.py).

```python
raw = {'id':'00123','region':'NA','amount':'1,25'}
print(raw['id'],raw['region'],float(raw['amount'].replace(',','.')))
print(int(raw['id']))
```

Expected output

```text
00123 NA 1.25
123
```

Compare the [independent four-row importing task](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/03-check-what-an-importer-changes.md) and run `python check_cleaning.py` from the course root.

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-7-3-1-1-part-3"></a>

<p class="lesson-band"><strong>Subsection 7.3.1.1 / Steps 6–7 · Model and app · What would be lost by converting the customer or call ID into a number?</strong></p>

<a id="lesson-7-3-1-1-step-6"></a>

### 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Keep literal identifiers and category names as text while parsing numeric columns under their own rules.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-3-1-1-step-7"></a>

### 7. Show the complete client-application-to-model flow

Keep literal identifiers and category names as text while parsing numeric columns under their own rules.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-7-3-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

### Practical quiz

> [!TIP]
> Interpret 00007, NA and blank amount under this same contract. Which field becomes missing?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-3-1-1.md) · [Fresh retry](practice/7-3-1-1.md)

Continue when you can give both the result and the reason for the action.

<a id="lesson-7-3-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Keep literal identifiers and category names as text while parsing numeric columns under their own rules.

**Check your understanding.** What would be lost by converting the customer or call ID into a number?

**Try it.** In the ID call-0-00-0, may the parser discard zero padding as it would in an integer count?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-3-1-1)

**You’re ready to continue when you can protect identifiers and other text that resembles numbers during import** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.3.2 · Fixing Typos and Spelling Variations](02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair). There you will correct a known spelling variant while preserving evidence for unfamiliar values.

<!-- learning-navigation: start 7.3.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 15 of 33 in this chapter**
> 📍 Course step 117 of 579 · Current lesson 7.3.1.1
>
> **[Next → 7.3.2 Constrain a spelling repair](02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair)**
>
> [← Previous · 7.3.1 Decode a date from the supplier's contract](#decode-a-date-from-the-suppliers-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-3-1-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-1-1.png)

<!-- learning-navigation: end 7.3.1.1 bottom -->
