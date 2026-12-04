<!-- node-id: 30.7; role: topic -->
# Additional Datasets by Domain

**By the end of this unit, you can specify new inputs and outputs before transferring the project to another domain.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → 30.7 Additional Datasets by Domain

**Build on the parent lesson.** [30 · Practice Datasets](../README.md#practice-datasets) introduces how to check whether a second dataset supports the same prediction question.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Additional Datasets by Domain](#lesson-30-7-part-1) · [2. Work it out · Specify new inputs and outputs before transferring the project to another domain](#lesson-30-7-part-2) · [3. Model and app · Which facts should be checked when a dataset is transferred to a different application?](#lesson-30-7-part-3) · [Practice and answers](#lesson-30-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 22 of 22 in this chapter**
> 📍 Course step 486 of 579 · Current lesson 30.7
>
> **[Next → 31 Practical Projects and Real-World Applications](../../31-practical-projects-and-real-world-applications/README.md#practical-projects-and-real-world-applications)**
>
> [← Previous · 30.6.1 Google Play Store Apps Dataset](../06-data-cleaning-practice-datasets/01-google-play-store-apps-dataset.md#google-play-store-apps-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-7)

<!-- learning-navigation: end 30.7 top -->

</details>

<a id="lesson-30-7-part-1"></a>

<p class="lesson-band"><strong>Topic 30.7 / Steps 1–3 · Additional Datasets by Domain</strong></p>

<a id="lesson-30-7-step-1"></a>

## 1. Introduction: build intuition

A recording needs samples and a sampling rate. Which grouping unit matters in a new domain?

For each new domain check row identity, units, collection time, target and permission to use the data.

<a id="lesson-30-7-step-2"></a>

## 2. What it is and why it matters

For speech keep speakers disjoint when evaluating on new speakers. For forecasting order events by time. For retrieval, group repeated versions of a query if deployment requires unseen intents. Select the split that represents the intended prediction unit.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Choose domain data only when its input medium and reference outcomes match the new application.

<a id="lesson-30-7-part-2"></a>

<p class="lesson-band"><strong>Topic 30.7 / Steps 4–5 · Work it out · Specify new inputs and outputs before transferring the project to another domain</strong></p>

<a id="lesson-30-7-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![domain = 'speech' gives speaker.](../../assets/figures/30-practice-datasets/07-additional-datasets-by-domain/figures/30-7.png)

Follow the input into the calculation. Explain what information can recur across partitions in the real application and design the evaluation around that boundary.

<a id="lesson-30-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A recording needs samples and a sampling rate. Use this case to specify new inputs and outputs before transferring the project to another domain.

**Worked reasoning.** Adding a channel name to a tabular request cannot represent those measurements. Define the new data contract first.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>domain</code> | <code>&#x27;speech&#x27;</code> |
| Terminal · final line | <code>speaker</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/07-additional-datasets-by-domain/examples/30-7.py`. [Open the script](examples/30-7.py).

```python
domain = 'speech'
print({'speech':'speaker','forecast':'time','retrieval':'query family'}[domain])
```

Expected output

```text
speaker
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

<a id="lesson-30-7-part-3"></a>

<p class="lesson-band"><strong>Topic 30.7 / Steps 6–7 · Model and app · Which facts should be checked when a dataset is transferred to a different application?</strong></p>

<a id="lesson-30-7-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

For each new domain check row identity, units, collection time, target and permission to use the data. A familiar column name alone establishes none of them.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

A familiar column name alone establishes none of them.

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

<a id="quiz-30-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `domain` to `'forecast'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-7.md) · [Fresh retry](practice/30-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-30-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** For each new domain check row identity, units, collection time, target and permission to use the data. A familiar column name alone establishes none of them.

**Check your understanding.** Which facts should be checked when a dataset is transferred to a different application?

**Try it.** Before substituting an audio or text dataset for the call table, what does the client contract need to specify?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-7)

**You’re ready to continue when you can specify new inputs and outputs before transferring the project to another domain** on the closing exercise and explain how you checked your answer.

**Next unit.** [31 · Practical Projects and Real-World Applications](../../31-practical-projects-and-real-world-applications/README.md#practical-projects-and-real-world-applications). There you will assemble evidence that lets another learner repeat one complete project.

<!-- learning-navigation: start 30.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 22 of 22 in this chapter**
> 📍 Course step 486 of 579 · Current lesson 30.7
>
> **[Next → 31 Practical Projects and Real-World Applications](../../31-practical-projects-and-real-world-applications/README.md#practical-projects-and-real-world-applications)**
>
> [← Previous · 30.6.1 Google Play Store Apps Dataset](../06-data-cleaning-practice-datasets/01-google-play-store-apps-dataset.md#google-play-store-apps-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-7)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/07-additional-datasets-by-domain/figures/30-7.png)

<!-- learning-navigation: end 30.7 bottom -->
