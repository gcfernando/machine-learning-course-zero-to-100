<!-- node-id: 7.5.2; role: section -->
# Do not turn every nonempty string into true

**By the end of this unit, you can parse a yes-or-no field using its declared vocabulary.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.5 Cleaning Specific Data Types](README.md#give-each-field-a-contract) → 7.5.2 Boolean Data

**Build on the parent lesson.** [7.5 · Cleaning Specific Data Types](README.md#give-each-field-a-contract) introduces how to write a validation rule appropriate to a field’s data type.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Do not turn every nonempty string into true](#lesson-7-5-2-part-1) · [2. Work it out · Parse a yes-or-no field using its declared vocabulary](#lesson-7-5-2-part-2) · [3. Model and app · Should the string “false” be accepted as a prior-contact count?](#lesson-7-5-2-part-3) · [Practice and answers](#lesson-7-5-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.5.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 27 of 33 in this chapter**
> 📍 Course step 129 of 579 · Current lesson 7.5.2
>
> **[Next → 7.5.3 Put two clock readings on one timeline](03-date-and-time-data.md#put-two-clock-readings-on-one-timeline)**
>
> [← Previous · 7.5.1 Preserve meaning when cleaning text](01-text-data-cleaning.md#preserve-meaning-when-cleaning-text)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-2)

<!-- learning-navigation: end 7.5.2 top -->

</details>

<a id="lesson-7-5-2-part-1"></a>

<p class="lesson-band"><strong>Section 7.5.2 / Steps 1–3 · Do not turn every nonempty string into true</strong></p>

<a id="lesson-7-5-2-step-1"></a>

## 1. Introduction: build intuition

The string “0” contains a character. Should the string “false” be accepted as a prior-contact count?

Parse booleans by meaning.

<a id="lesson-7-5-2-step-2"></a>

## 2. What it is and why it matters

The string No contains characters, so Python bool('No') returns True. Interpret documented token meanings explicitly. Keep an unknown code and a missing value distinguishable from a known false value.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-5-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Parse Boolean fields against explicit allowed literals. Nonempty text is an unsuitable substitute for a truth rule.

<a id="lesson-7-5-2-part-2"></a>

<p class="lesson-band"><strong>Section 7.5.2 / Steps 4–5 · Work it out · Parse a yes-or-no field using its declared vocabulary</strong></p>

<a id="lesson-7-5-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

<a id="lesson-7-5-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** The string “0” contains a character. Use this case to parse a yes-or-no field using its declared vocabulary.

**Worked reasoning.** A nonempty-string test calls it true. Use an explicit mapping if the source defines “0” as false.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.5.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>mapping</code> | <code>{&#x27;y&#x27;: True, &#x27;n&#x27;: False}</code> |
| Terminal · final line | <code>&#x27;&#x27; None</code> |

</details>

**Run the miniature calculation.**

![Y → true; N → false; blank → absent](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-2.py`. [Open the script](examples/7-5-2.py).

```python
mapping = {'y':True,'n':False}
for raw in ['Y','N','']:
    print(repr(raw),mapping.get(raw.lower()))
```

Expected output

```text
'Y' True
'N' False
'' None
```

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

<a id="lesson-7-5-2-part-3"></a>

<p class="lesson-band"><strong>Section 7.5.2 / Steps 6–7 · Model and app · Should the string “false” be accepted as a prior-contact count?</strong></p>

<a id="lesson-7-5-2-step-6"></a>

## 6. Show how to apply the concept to a model

No. A count is an integer or null and the backend checks its type.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-5-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A language’s treatment of a nonempty string can be misleading.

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

<a id="quiz-7-5-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Map yes, no and blank after adding the two full words. How many known positives are there?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-2.md) · [Fresh retry](practice/7-5-2.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-5-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Parse booleans by meaning. A language’s treatment of a nonempty string can be misleading.

**Check your understanding.** Should the string “false” be accepted as a prior-contact count?

**Try it.** A text field contains “0”. Why is testing only whether the string is nonempty a poor way to parse a binary outcome?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-5-2)

**You’re ready to continue when you can parse a yes-or-no field using its declared vocabulary** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.5.3 · Date and Time Data](03-date-and-time-data.md#put-two-clock-readings-on-one-timeline). There you will compare timestamps after accounting for their time zones.

<!-- learning-navigation: start 7.5.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 27 of 33 in this chapter**
> 📍 Course step 129 of 579 · Current lesson 7.5.2
>
> **[Next → 7.5.3 Put two clock readings on one timeline](03-date-and-time-data.md#put-two-clock-readings-on-one-timeline)**
>
> [← Previous · 7.5.1 Preserve meaning when cleaning text](01-text-data-cleaning.md#preserve-meaning-when-cleaning-text)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-2.png)

<!-- learning-navigation: end 7.5.2 bottom -->
