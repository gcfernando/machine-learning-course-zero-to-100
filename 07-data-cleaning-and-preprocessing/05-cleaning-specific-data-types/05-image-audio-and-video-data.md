<!-- node-id: 7.5.5; role: section -->
# Check a media asset against its label

**By the end of this unit, you can identify which media measurements a call row actually supplies.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.5 Cleaning Specific Data Types](README.md#give-each-field-a-contract) → 7.5.5 Image, Audio, and Video Data

**Build on the parent lesson.** [7.5 · Cleaning Specific Data Types](README.md#give-each-field-a-contract) introduces how to write a validation rule appropriate to a field’s data type.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Check a media asset against its label](#lesson-7-5-5-part-1) · [2. Work it out · Identify which media measurements a call row actually supplies](#lesson-7-5-5-part-2) · [3. Model and app · Can an email channel value stand in for the contents of an email attachment?](#lesson-7-5-5-part-3) · [Practice and answers](#lesson-7-5-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.5.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 30 of 33 in this chapter**
> 📍 Course step 132 of 579 · Current lesson 7.5.5
>
> **[Next → 7.5.6 Validate coordinates and links](06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links)**
>
> [← Previous · 7.5.4 Preserve an integer identifier exactly](04-large-numbers.md#preserve-an-integer-identifier-exactly)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-5)

<!-- learning-navigation: end 7.5.5 top -->

</details>

<a id="lesson-7-5-5-part-1"></a>

<p class="lesson-band"><strong>Section 7.5.5 / Steps 1–3 · Check a media asset against its label</strong></p>

<a id="lesson-7-5-5-step-1"></a>

## 1. Introduction: build intuition

A channel value of phone tells you how contact was planned. Can an email channel value stand in for the contents of an email attachment?

For a media task, validate the asset, label and ownership of the example together.

<a id="lesson-7-5-5-step-2"></a>

## 2. What it is and why it matters

This tiny grayscale image has two rows of three pixels. Each pixel must have an integer intensity from 0 to 255. Check the dimensions and value range before resizing or training. A byte hash can catch exact duplicate files; view a labeled sample to detect tags that the file checks cannot validate. For audio also check sample rate and duration; for video check frame order and source identity.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-5-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Check asset identity, decoding and the label link before treating a recording or image as training evidence.

<a id="lesson-7-5-5-part-2"></a>

<p class="lesson-band"><strong>Section 7.5.5 / Steps 4–5 · Work it out · Identify which media measurements a call row actually supplies</strong></p>

<a id="lesson-7-5-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

<a id="lesson-7-5-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A channel value of phone tells you how contact was planned. Use this case to identify which media measurements a call row actually supplies.

**Worked reasoning.** It supplies neither sound samples nor a transcript. A speech task needs an actual recording with a matching event ID.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.5.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>pixels</code> | <code>[[10, 20, 30], [0, 255, 90]]</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

![Row 1: 10 20 30; Row 2: 0 255 90](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-5.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-5.py`. [Open the script](examples/7-5-5.py).

```python
pixels = [[10,20,30],[0,255,90]]
print(len(pixels),len(pixels[0]))
print(all(0<=v<=255 for row in pixels for v in row))
```

Expected output

```text
2 3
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

<a id="lesson-7-5-5-part-3"></a>

<p class="lesson-band"><strong>Section 7.5.5 / Steps 6–7 · Model and app · Can an email channel value stand in for the contents of an email attachment?</strong></p>

<a id="lesson-7-5-5-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

For a media task, validate the asset, label and ownership of the example together.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-5-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

For a media task, validate the asset, label and ownership of the example together.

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

<a id="quiz-7-5-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Replace 255 with 300 under the same eight-bit contract. How should the importer respond?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-5.md) · [Fresh retry](practice/7-5-5.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-5-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** For a media task, validate the asset, label and ownership of the example together.

**Check your understanding.** Can an email channel value stand in for the contents of an email attachment?

**Try it.** A row says phone but has no recording. What evidence would you need before using it as a labeled speech example?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-5-5)

**You’re ready to continue when you can identify which media measurements a call row actually supplies** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.5.6 · Prepare Spatial and Graph Records](06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links). There you will verify that a linked observation belongs to the intended event and is valid for its type.

<!-- learning-navigation: start 7.5.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 30 of 33 in this chapter**
> 📍 Course step 132 of 579 · Current lesson 7.5.5
>
> **[Next → 7.5.6 Validate coordinates and links](06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links)**
>
> [← Previous · 7.5.4 Preserve an integer identifier exactly](04-large-numbers.md#preserve-an-integer-identifier-exactly)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-5)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-5.png)

<!-- learning-navigation: end 7.5.5 bottom -->
