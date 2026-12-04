<!-- node-id: 7.3.3; role: section -->
# Check values together

**By the end of this unit, you can use field validation to distinguish permitted unknowns from impossible inputs.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.3 Fixing Inconsistent Data](README.md#normalize-units-before-comparing-values) → 7.3.3 Validating Data

**Build on the parent lesson.** [7.3 · Fixing Inconsistent Data](README.md#normalize-units-before-comparing-values) introduces how to standardize representations without changing what the original values mean.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Check values together](#lesson-7-3-3-part-1) · [2. Work it out · Use field validation to distinguish permitted unknowns from impossible inputs](#lesson-7-3-3-part-2) · [3. Model and app · Which two valid-looking timestamps could together violate the training contract?](#lesson-7-3-3-part-3) · [Practice and answers](#lesson-7-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 17 of 33 in this chapter**
> 📍 Course step 119 of 579 · Current lesson 7.3.3
>
> **[Next → 7.4 Handling outliers](../04-handling-outliers/README.md#handling-outliers)**
>
> [← Previous · 7.3.2 Constrain a spelling repair](02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-3-3)

<!-- learning-navigation: end 7.3.3 top -->

</details>

<a id="lesson-7-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 7.3.3 / Steps 1–3 · Check values together</strong></p>

<a id="lesson-7-3-3-step-1"></a>

## 1. Introduction: build intuition

A count may be blank or a nonnegative integer. Which two valid-looking timestamps could together violate the training contract?

Check relationships between fields as well as each field’s type.

<a id="lesson-7-3-3-step-2"></a>

## 2. What it is and why it matters

A trip's finish time cannot precede its start. Each timestamp might be valid alone yet the pair can be impossible. Check identity, unit, field limits and cross-field relationships before learning any model-dependent rule.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Check relationships between fields after individual parsing. A valid timestamp can still contradict the event it describes.

<a id="lesson-7-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 7.3.3 / Steps 4–5 · Work it out · Use field validation to distinguish permitted unknowns from impossible inputs</strong></p>

<a id="lesson-7-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

<a id="lesson-7-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A count may be blank or a nonnegative integer. Use this case to use field validation to distinguish permitted unknowns from impossible inputs.

**Worked reasoning.** Test 0 and −1 by hand. Zero passes the lower bound and −1 fails it before any model calculation.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>trips</code> | <code>[[&#x27;A&#x27;, 2, 5], [&#x27;B&#x27;, 8, 6]]</code> |
| Terminal · final line | <code>B end_before_start</code> |

</details>

**Run the miniature calculation.**

![A: 2 → 5; B: 8 → 6](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-3.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/examples/7-3-3.py`. [Open the script](examples/7-3-3.py).

```python
trips = [('A',2,5),('B',8,6)]
for key,start,end in trips:
    print(key,'accept' if end>=start else 'end_before_start')
```

Expected output

```text
A accept
B end_before_start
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

<a id="lesson-7-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 7.3.3 / Steps 6–7 · Model and app · Which two valid-looking timestamps could together violate the training contract?</strong></p>

<a id="lesson-7-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

A label-availability timestamp fewer than ten days after prediction conflicts with the generator contract even if both timestamps parse.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check relationships between fields as well as each field’s type.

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

<a id="quiz-7-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Under a contract allowing zero-duration jobs, classify (5,5) and (7,4).

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-3-3.md) · [Fresh retry](practice/7-3-3.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Check relationships between fields as well as each field’s type.

**Check your understanding.** Which two valid-looking timestamps could together violate the training contract?

**Try it.** A record’s label release precedes its prediction time. Both dates parse successfully. What additional check catches the issue?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-3-3)

**You’re ready to continue when you can use field validation to distinguish permitted unknowns from impossible inputs** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.4 · Handling Outliers](../04-handling-outliers/README.md#handling-outliers). There you will investigate an extreme measurement before choosing a response.

<!-- learning-navigation: start 7.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 17 of 33 in this chapter**
> 📍 Course step 119 of 579 · Current lesson 7.3.3
>
> **[Next → 7.4 Handling outliers](../04-handling-outliers/README.md#handling-outliers)**
>
> [← Previous · 7.3.2 Constrain a spelling repair](02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-3-3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-3.png)

<!-- learning-navigation: end 7.3.3 bottom -->
