<!-- node-id: 30.1; role: topic -->
# How to Use These Datasets

**By the end of this unit, you can describe a dataset using both its rows and the entities behind them.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → 30.1 How to Use These Datasets

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 30.1.1 | Section | [Specify and Verify a Dataset Card](01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card) |

**Build on the parent lesson.** [30 · Practice Datasets](../README.md#practice-datasets) introduces how to check whether a second dataset supports the same prediction question.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. How to Use These Datasets](#lesson-30-1-part-1) · [2. Work it out · Describe a dataset using both its rows and the entities behind them](#lesson-30-1-part-2) · [3. Model and app · What does one row mean in the call dataset and why check that in a new dataset?](#lesson-30-1-part-3) · [Practice and answers](#lesson-30-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 2 of 22 in this chapter**
> 📍 Course step 466 of 579 · Current lesson 30.1
>
> **[Next → 30.1.1 Specify and Verify a Dataset Card](01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card)**
>
> [← Previous · 30 Practice Datasets](../README.md#practice-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-1)

<!-- learning-navigation: end 30.1 top -->

</details>

<a id="lesson-30-1-part-1"></a>

<p class="lesson-band"><strong>Topic 30.1 / Steps 1–3 · How to Use These Datasets</strong></p>

<a id="lesson-30-1-step-1"></a>

## 1. Introduction: build intuition

Four calls made to two people give four opportunities and two customers. What is one observation?

Read a dataset card alongside a few raw rows.

<a id="lesson-30-1-step-2"></a>

## 2. What it is and why it matters

Before choosing a dataset, write down the prediction time, unit, intended decision, source and limitations. A table may have several records for one person, app or property. Splitting rows at random can send nearly identical cases to both train and test.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Read the dataset card and identify repeated observational units before splitting examples.

<a id="lesson-30-1-part-2"></a>

<p class="lesson-band"><strong>Topic 30.1 / Steps 4–5 · Work it out · Describe a dataset using both its rows and the entities behind them</strong></p>

<a id="lesson-30-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![ids = ['a', 'a', 'b'] gives 3 rows; 2 entities.](../../assets/figures/30-practice-datasets/01-how-to-use-these-datasets/figures/30-1.png)

Follow the input into the calculation. Explain whether the deployment question concerns new records of observed entities or completely new entities.

<a id="lesson-30-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Four calls made to two people give four opportunities and two customers. Use this case to describe a dataset using both its rows and the entities behind them.

**Worked reasoning.** Reporting both counts explains why a random row split may reuse a person.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>ids</code> | <code>[&#x27;a&#x27;, &#x27;a&#x27;, &#x27;b&#x27;]</code> |
| Terminal · final line | <code>3 rows; 2 entities</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/01-how-to-use-these-datasets/examples/30-1.py`. [Open the script](examples/30-1.py).

```python
ids = ['a', 'a', 'b']
print(len(ids),'rows;',len(set(ids)),'entities')
```

Expected output

```text
3 rows; 2 entities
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

<a id="lesson-30-1-part-3"></a>

<p class="lesson-band"><strong>Topic 30.1 / Steps 6–7 · Model and app · What does one row mean in the call dataset and why check that in a new dataset?</strong></p>

<a id="lesson-30-1-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Read a dataset card alongside a few raw rows. Use the call file's count, category and delayed target as a checklist for another dataset.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use the call file's count, category and delayed target as a checklist for another dataset.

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

<a id="quiz-30-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `ids` to `['b', 'c', 'd']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-1.md) · [Fresh retry](practice/30-1.md). Move on when you can justify your output on a new case.

- [30.1.1 Specify and Verify a Dataset Card](01-specify-and-verify-a-dataset-card.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-30-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Read a dataset card alongside a few raw rows. Use the call file's count, category and delayed target as a checklist for another dataset.

**Check your understanding.** What does one row mean in the call dataset and why check that in a new dataset?

**Try it.** A practice file has three rows but one repeated customer ID throughout. What two counts should its description give?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-1)

**You’re ready to continue when you can describe a dataset using both its rows and the entities behind them** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.1.1 · Specify and Verify a Dataset Card](01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card). There you will write a dataset description that identifies the target and limits of its evidence.

<!-- learning-navigation: start 30.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 2 of 22 in this chapter**
> 📍 Course step 466 of 579 · Current lesson 30.1
>
> **[Next → 30.1.1 Specify and Verify a Dataset Card](01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card)**
>
> [← Previous · 30 Practice Datasets](../README.md#practice-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/01-how-to-use-these-datasets/figures/30-1.png)

<!-- learning-navigation: end 30.1 bottom -->
