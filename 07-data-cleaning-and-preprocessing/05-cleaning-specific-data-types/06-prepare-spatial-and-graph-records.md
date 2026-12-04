<!-- node-id: 7.5.6; role: section -->
# Validate coordinates and links

**By the end of this unit, you can verify that a linked observation belongs to the intended event and is valid for its type.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.5 Cleaning Specific Data Types](README.md#give-each-field-a-contract) → 7.5.6 Prepare Spatial and Graph Records

**Build on the parent lesson.** [7.5 · Cleaning Specific Data Types](README.md#give-each-field-a-contract) introduces how to write a validation rule appropriate to a field’s data type.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Validate coordinates and links](#lesson-7-5-6-part-1) · [2. Work it out · Verify that a linked observation belongs to the intended event and is valid for its type](#lesson-7-5-6-part-2) · [3. Model and app · Can a customer index be interpreted as a map coordinate?](#lesson-7-5-6-part-3) · [Practice and answers](#lesson-7-5-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.5.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 31 of 33 in this chapter**
> 📍 Course step 133 of 579 · Current lesson 7.5.6
>
> **[Next → 7.6 Count the rare class before resampling](../06-handling-imbalanced-data/README.md#count-the-rare-class-before-resampling)**
>
> [← Previous · 7.5.5 Check a media asset against its label](05-image-audio-and-video-data.md#check-a-media-asset-against-its-label)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-6)

<!-- learning-navigation: end 7.5.6 top -->

</details>

<a id="lesson-7-5-6-part-1"></a>

<p class="lesson-band"><strong>Section 7.5.6 / Steps 1–3 · Validate coordinates and links</strong></p>

<a id="lesson-7-5-6-step-1"></a>

## 1. Introduction: build intuition

A file opens successfully but names another call. Can a customer index be interpreted as a map coordinate?

Require coordinate conventions and link endpoints before treating a record as spatial or relational data.

<a id="lesson-7-5-6-step-2"></a>

## 2. What it is and why it matters

A latitude in degrees is between −90 and 90. A longitude is between −180 and 180. First check the coordinate reference system, axis order and units. Graph links also need stable endpoints; a link to a missing node is an unresolved reference. Keep related locations or connected entities together if their overlap would leak information during evaluation.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-5-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Verify source, coordinates and referential identity wherever a row points to another record or asset.

<a id="lesson-7-5-6-part-2"></a>

<p class="lesson-band"><strong>Section 7.5.6 / Steps 4–5 · Work it out · Verify that a linked observation belongs to the intended event and is valid for its type</strong></p>

<a id="lesson-7-5-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

<a id="lesson-7-5-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A file opens successfully but names another call. Use this case to verify that a linked observation belongs to the intended event and is valid for its type.

**Worked reasoning.** The link works technically, yet the record cannot be attached to this event. Check identity as well as file format.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.5.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>places</code> | <code>{&#x27;A&#x27;: [51, 10], &#x27;B&#x27;: [92, 11]}</code> |
| Terminal · final line | <code>False</code> |

</details>

**Run the miniature calculation.**

![A: 51°,10°; B: 92°,11°; Edge A → C](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-6.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-6.py`. [Open the script](examples/7-5-6.py).

```python
places = {'A':(51,10),'B':(92,11)}
for key,(lat,lon) in places.items():
    print(key, -90<=lat<=90 and -180<=lon<=180)
print('C' in places)
```

Expected output

```text
A True
B False
False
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

<a id="lesson-7-5-6-part-3"></a>

<p class="lesson-band"><strong>Section 7.5.6 / Steps 6–7 · Model and app · Can a customer index be interpreted as a map coordinate?</strong></p>

<a id="lesson-7-5-6-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Require coordinate conventions and link endpoints before treating a record as spatial or relational data.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-5-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Require coordinate conventions and link endpoints before treating a record as spatial or relational data.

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

<a id="quiz-7-5-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A location reads (12,95). Does passing the range test establish that the axes and reference system were supplied correctly?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-6.md) · [Fresh retry](practice/7-5-6.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-5-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Require coordinate conventions and link endpoints before treating a record as spatial or relational data.

**Check your understanding.** Can a customer index be interpreted as a map coordinate?

**Try it.** A supplied recording link resolves to a file for a different call. Which validation has failed even though the link opens?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-5-6)

**You’re ready to continue when you can verify that a linked observation belongs to the intended event and is valid for its type** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.6 · Handling Imbalanced Data](../06-handling-imbalanced-data/README.md#count-the-rare-class-before-resampling). There you will change the class balance of training data without altering the final evaluation group.

<!-- learning-navigation: start 7.5.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 31 of 33 in this chapter**
> 📍 Course step 133 of 579 · Current lesson 7.5.6
>
> **[Next → 7.6 Count the rare class before resampling](../06-handling-imbalanced-data/README.md#count-the-rare-class-before-resampling)**
>
> [← Previous · 7.5.5 Check a media asset against its label](05-image-audio-and-video-data.md#check-a-media-asset-against-its-label)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-6)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-6.png)

<!-- learning-navigation: end 7.5.6 bottom -->
