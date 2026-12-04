<!-- node-id: 7.5.3; role: section -->
# Put two clock readings on one timeline

**By the end of this unit, you can compare timestamps after accounting for their time zones.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.5 Cleaning Specific Data Types](README.md#give-each-field-a-contract) → 7.5.3 Date and Time Data

**Build on the parent lesson.** [7.5 · Cleaning Specific Data Types](README.md#give-each-field-a-contract) introduces how to write a validation rule appropriate to a field’s data type.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Put two clock readings on one timeline](#lesson-7-5-3-part-1) · [2. Work it out · Compare timestamps after accounting for their time zones](#lesson-7-5-3-part-2) · [3. Model and app · Could two differently formatted clock readings represent the same instant?](#lesson-7-5-3-part-3) · [Practice and answers](#lesson-7-5-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.5.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 28 of 33 in this chapter**
> 📍 Course step 130 of 579 · Current lesson 7.5.3
>
> **[Next → 7.5.4 Preserve an integer identifier exactly](04-large-numbers.md#preserve-an-integer-identifier-exactly)**
>
> [← Previous · 7.5.2 Do not turn every nonempty string into true](02-boolean-data.md#do-not-turn-every-nonempty-string-into-true)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-3)

<!-- learning-navigation: end 7.5.3 top -->

</details>

<a id="lesson-7-5-3-part-1"></a>

<p class="lesson-band"><strong>Section 7.5.3 / Steps 1–3 · Put two clock readings on one timeline</strong></p>

<a id="lesson-7-5-3-step-1"></a>

## 1. Introduction: build intuition

Could two differently formatted clock readings represent the same instant?

Represent prediction and outcome times on the same UTC timeline.

<a id="lesson-7-5-3-step-2"></a>

## 2. What it is and why it matters

A departure at 09:00 with offset +02:00 is 07:00 UTC. An arrival at 08:00 UTC is one hour later. Subtracting naive local clock fields would suggest a negative duration. Keep the original offset for audit. Local weekday or hour features also need the correct local timezone.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-5-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Resolve time zones before comparing clocks, computing delays or splitting events by date.

<a id="lesson-7-5-3-part-2"></a>

<p class="lesson-band"><strong>Section 7.5.3 / Steps 4–5 · Work it out · Compare timestamps after accounting for their time zones</strong></p>

<a id="lesson-7-5-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

<a id="lesson-7-5-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** At UTC+2, 02:00 refers to 00:00 UTC on the same date. Use this case to compare timestamps after accounting for their time zones.

**Worked reasoning.** Convert to one common time basis before subtracting timestamps.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.5.3.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

![09:00 +02 = 07:00 UTC; Arrival 08:00 UTC](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-3.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-3.py`. [Open the script](examples/7-5-3.py).

```python
from datetime import datetime
a = datetime.fromisoformat('2025-06-02T09:00:00+02:00')
b = datetime.fromisoformat('2025-06-02T08:00:00+00:00')
print((b-a).total_seconds()/3600)
```

Expected output

```text
1.0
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

<a id="lesson-7-5-3-part-3"></a>

<p class="lesson-band"><strong>Section 7.5.3 / Steps 6–7 · Model and app · Could two differently formatted clock readings represent the same instant?</strong></p>

<a id="lesson-7-5-3-step-6"></a>

## 6. Show how to apply the concept to a model

Yes if timezone offsets are handled correctly. This fixture requires UTC, so normalize under a declared import rule before comparison.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-5-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Represent prediction and outcome times on the same UTC timeline.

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

<a id="quiz-7-5-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Departure is 14:00 +01 and arrival is 14:45 UTC. Compute elapsed time.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-3.md) · [Fresh retry](practice/7-5-3.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-5-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Represent prediction and outcome times on the same UTC timeline.

**Check your understanding.** Could two differently formatted clock readings represent the same instant?

**Try it.** Do January 1 at 01:00 UTC+1 and January 1 at 00:00 UTC represent two different instants?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-5-3)

**You’re ready to continue when you can compare timestamps after accounting for their time zones** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.5.4 · Large Numbers](04-large-numbers.md#preserve-an-integer-identifier-exactly). There you will retain exact identifiers and check precision when reading large numbers.

<!-- learning-navigation: start 7.5.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 28 of 33 in this chapter**
> 📍 Course step 130 of 579 · Current lesson 7.5.3
>
> **[Next → 7.5.4 Preserve an integer identifier exactly](04-large-numbers.md#preserve-an-integer-identifier-exactly)**
>
> [← Previous · 7.5.2 Do not turn every nonempty string into true](02-boolean-data.md#do-not-turn-every-nonempty-string-into-true)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-3.png)

<!-- learning-navigation: end 7.5.3 bottom -->
