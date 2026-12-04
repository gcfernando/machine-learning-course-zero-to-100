<!-- node-id: 7.5; role: topic -->
# Give each field a contract

**By the end of this unit, you can write a validation rule appropriate to a field’s data type.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → 7.5 Cleaning Specific Data Types

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 7.5.1 | Section | [Preserve meaning when cleaning text](01-text-data-cleaning.md#preserve-meaning-when-cleaning-text) |
| 7.5.2 | Section | [Do not turn every nonempty string into true](02-boolean-data.md#do-not-turn-every-nonempty-string-into-true) |
| 7.5.3 | Section | [Put two clock readings on one timeline](03-date-and-time-data.md#put-two-clock-readings-on-one-timeline) |
| 7.5.4 | Section | [Preserve an integer identifier exactly](04-large-numbers.md#preserve-an-integer-identifier-exactly) |
| 7.5.5 | Section | [Check a media asset against its label](05-image-audio-and-video-data.md#check-a-media-asset-against-its-label) |
| 7.5.6 | Section | [Validate coordinates and links](06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links) |

**Build on the parent lesson.** [7 · Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) introduces how to choose how to handle a replay, a missing count and an invalid count.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Give each field a contract](#lesson-7-5-part-1) · [2. Work it out · Write a validation rule appropriate to a field’s data type](#lesson-7-5-part-2) · [3. Model and app · Which fields may appear in a valid prediction request?](#lesson-7-5-part-3) · [Practice and answers](#lesson-7-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 25 of 33 in this chapter**
> 📍 Course step 127 of 579 · Current lesson 7.5
>
> **[Next → 7.5.1 Preserve meaning when cleaning text](01-text-data-cleaning.md#preserve-meaning-when-cleaning-text)**
>
> [← Previous · 7.4.3 Choose a robust response to an extreme value](../04-handling-outliers/03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5)

<!-- learning-navigation: end 7.5 top -->

</details>

<a id="lesson-7-5-part-1"></a>

<p class="lesson-band"><strong>Topic 7.5 / Steps 1–3 · Give each field a contract</strong></p>

<a id="lesson-7-5-step-1"></a>

## 1. Introduction: build intuition

Try the text “two” in an integer count field. Which fields may appear in a valid prediction request?

Specify the name, type, unit and time of availability for each field that crosses the app boundary.

<a id="lesson-7-5-step-2"></a>

## 2. What it is and why it matters

The characters 001, 0 and 1 belong to different fields. The first is a depot ID whose zeros matter, the second is a measured count, and the third is an approved true code. Reading all three as numbers destroys part of the ID. Retain input type, unit and mapping per field.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Define a field’s type, unit, validity and missing policy before writing a converter.

<a id="lesson-7-5-part-2"></a>

<p class="lesson-band"><strong>Topic 7.5 / Steps 4–5 · Work it out · Write a validation rule appropriate to a field’s data type</strong></p>

<a id="lesson-7-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

<a id="lesson-7-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Try the text “two” in an integer count field. Use this case to write a validation rule appropriate to a field’s data type.

**Worked reasoning.** A human can guess its meaning, but the service contract requires a numerical count. Handle text categories separately.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>row</code> | <code>[&#x27;001&#x27;, &#x27;0&#x27;, &#x27;1&#x27;]</code> |
| Terminal · final line | <code>001 0 True</code> |

</details>

**Run the miniature calculation.**

![ID: 001; Count: 0; Active: True](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5.py`. [Open the script](examples/7-5.py).

```python
row = ['001','0','1']
print(row[0],int(row[1]),{'1':True,'0':False}[row[2]])
```

Expected output

```text
001 0 True
```



**Noise reduction.** For three successive readings 5, 6 and 40, a median filter gives 6. Before replacing 40, check whether a real event occurred. A centered window also uses future readings, so it is unsuitable for a strictly online prediction.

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

<a id="lesson-7-5-part-3"></a>

<p class="lesson-band"><strong>Topic 7.5 / Steps 6–7 · Model and app · Which fields may appear in a valid prediction request?</strong></p>

<a id="lesson-7-5-step-6"></a>

## 6. Show how to apply the concept to a model

The schema tag, prior contact count and channel. An eventual outcome is an extra field and fails validation.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Specify the name, type, unit and time of availability for each field that crosses the app boundary.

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

<a id="quiz-7-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Parse ID 000, count 2 and active code 0.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5.md) · [Fresh retry](practice/7-5.md)

Continue when you can give both the result and the reason for the action.

- [7.5.1 Text Data Cleaning](01-text-data-cleaning.md)
- [7.5.2 Boolean Data](02-boolean-data.md)
- [7.5.3 Date and Time Data](03-date-and-time-data.md)
- [7.5.4 Large Numbers](04-large-numbers.md)
- [7.5.5 Image, Audio, and Video Data](05-image-audio-and-video-data.md)
- [7.5.6 Prepare Spatial and Graph Records](06-prepare-spatial-and-graph-records.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Specify the name, type, unit and time of availability for each field that crosses the app boundary.

**Check your understanding.** Which fields may appear in a valid prediction request?

**Try it.** Write two field rules that an incoming pre-call request can be checked against before it reaches the saved model.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-5)

**You’re ready to continue when you can write a validation rule appropriate to a field’s data type** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.5.1 · Text Data Cleaning](01-text-data-cleaning.md#preserve-meaning-when-cleaning-text). There you will decide whether a text normalization preserves the meaning of a field.

<!-- learning-navigation: start 7.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 25 of 33 in this chapter**
> 📍 Course step 127 of 579 · Current lesson 7.5
>
> **[Next → 7.5.1 Preserve meaning when cleaning text](01-text-data-cleaning.md#preserve-meaning-when-cleaning-text)**
>
> [← Previous · 7.4.3 Choose a robust response to an extreme value](../04-handling-outliers/03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5.png)

<!-- learning-navigation: end 7.5 bottom -->
