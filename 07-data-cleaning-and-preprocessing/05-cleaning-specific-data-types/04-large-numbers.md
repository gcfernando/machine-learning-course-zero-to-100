<!-- node-id: 7.5.4; role: section -->
# Preserve an integer identifier exactly

**By the end of this unit, you can retain exact identifiers and check precision when reading large numbers.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.5 Cleaning Specific Data Types](README.md#give-each-field-a-contract) → 7.5.4 Large Numbers

**Build on the parent lesson.** [7.5 · Cleaning Specific Data Types](README.md#give-each-field-a-contract) introduces how to write a validation rule appropriate to a field’s data type.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Preserve an integer identifier exactly](#lesson-7-5-4-part-1) · [2. Work it out · Retain exact identifiers and check precision when reading large numbers](#lesson-7-5-4-part-2) · [3. Model and app · Why carry call IDs as strings from CSV through an audit join?](#lesson-7-5-4-part-3) · [Practice and answers](#lesson-7-5-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.5.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 29 of 33 in this chapter**
> 📍 Course step 131 of 579 · Current lesson 7.5.4
>
> **[Next → 7.5.5 Check a media asset against its label](05-image-audio-and-video-data.md#check-a-media-asset-against-its-label)**
>
> [← Previous · 7.5.3 Put two clock readings on one timeline](03-date-and-time-data.md#put-two-clock-readings-on-one-timeline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-4)

<!-- learning-navigation: end 7.5.4 top -->

</details>

<a id="lesson-7-5-4-part-1"></a>

<p class="lesson-band"><strong>Section 7.5.4 / Steps 1–3 · Preserve an integer identifier exactly</strong></p>

<a id="lesson-7-5-4-step-1"></a>

## 1. Introduction: build intuition

Compare the text keys 0005 and 5. Why carry call IDs as strings from CSV through an audit join?

Treat identifiers as exact keys even when they contain digits too large for convenient numeric conversion.

<a id="lesson-7-5-4-step-2"></a>

## 2. What it is and why it matters

Consecutive large integers can map to the same 64-bit floating-point value. An identifier is a label, so keep its original text. For large measured counts choose a suitable integer type; log and scale only when useful for the modeled quantity. Printing in scientific notation does not repair lost precision.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-5-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Keep large identifiers in an exact representation. Floating-point arithmetic is unnecessary for identity.

<a id="lesson-7-5-4-part-2"></a>

<p class="lesson-band"><strong>Section 7.5.4 / Steps 4–5 · Work it out · Retain exact identifiers and check precision when reading large numbers</strong></p>

<a id="lesson-7-5-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

<a id="lesson-7-5-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Compare the text keys 0005 and 5. Use this case to retain exact identifiers and check precision when reading large numbers.

**Worked reasoning.** Converting both to numbers merges their representations. Check whether the field is a measurement or an identifier before choosing storage.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.5.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>a</code> | <code>&#x27;9007199254740992&#x27;</code> |
| Line 2 · <code>b</code> | <code>&#x27;9007199254740993&#x27;</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

![ID ends 992; ID ends 993; float can collide](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-4.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-4.py`. [Open the script](examples/7-5-4.py).

```python
a = '9007199254740992'
b = '9007199254740993'
print(a==b)
print(float(a)==float(b))
```

Expected output

```text
False
True
```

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

<a id="lesson-7-5-4-part-3"></a>

<p class="lesson-band"><strong>Section 7.5.4 / Steps 6–7 · Model and app · Why carry call IDs as strings from CSV through an audit join?</strong></p>

<a id="lesson-7-5-4-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Treat identifiers as exact keys even when they contain digits too large for convenient numeric conversion.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-5-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Treat identifiers as exact keys even when they contain digits too large for convenient numeric conversion.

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

<a id="quiz-7-5-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A rounded spreadsheet merges two IDs. Can casting its float column back to integer reconstruct both source IDs?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-4.md) · [Fresh retry](practice/7-5-4.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-5-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Treat identifiers as exact keys even when they contain digits too large for convenient numeric conversion.

**Check your understanding.** Why carry call IDs as strings from CSV through an audit join?

**Try it.** An incoming event key is the text 00017. Why store it as text rather than converting it to a floating-point number?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-5-4)

**You’re ready to continue when you can retain exact identifiers and check precision when reading large numbers** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.5.5 · Image, Audio, and Video Data](05-image-audio-and-video-data.md#check-a-media-asset-against-its-label). There you will identify which media measurements a call row actually supplies.

<!-- learning-navigation: start 7.5.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 29 of 33 in this chapter**
> 📍 Course step 131 of 579 · Current lesson 7.5.4
>
> **[Next → 7.5.5 Check a media asset against its label](05-image-audio-and-video-data.md#check-a-media-asset-against-its-label)**
>
> [← Previous · 7.5.3 Put two clock readings on one timeline](03-date-and-time-data.md#put-two-clock-readings-on-one-timeline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-4)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-4.png)

<!-- learning-navigation: end 7.5.4 bottom -->
