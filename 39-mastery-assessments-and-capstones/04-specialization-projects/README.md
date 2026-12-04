<!-- node-id: 39.4; role: topic -->
# Specialization Projects

**By the end of this unit, you can identify what changes and what stays comparable in a domain capstone.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) → 39.4 Specialization Projects

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 39.4.1 | Section | [Demonstrate Transfer in a Chosen Domain](01-demonstrate-transfer-in-a-chosen-domain.md#demonstrate-transfer-in-a-chosen-domain) |

**Build on the parent lesson.** [39 · Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) introduces how to provide evidence that another learner can use to check a claimed result.

**Before you start.** A capstone brings earlier skills together. A reviewer needs a record that links a claim to the exact input, procedure and observable result. [Revisit 31.5.1 · Document Portfolio Evidence](../../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence).

<!-- unit-reading-map -->

**In this unit**

[1. Specialization Projects](#lesson-39-4-part-1) · [2. Work it out · Identify what changes and what stays comparable in a domain capstone](#lesson-39-4-part-2) · [3. Model and app · Which observations and evaluation units must a new specialization supply?](#lesson-39-4-part-3) · [Practice and answers](#lesson-39-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 39.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 9 of 10 in this chapter**
> 📍 Course step 566 of 579 · Current lesson 39.4
>
> **[Next → 39.4.1 Demonstrate Transfer in a Chosen Domain](01-demonstrate-transfer-in-a-chosen-domain.md#demonstrate-transfer-in-a-chosen-domain)**
>
> [← Previous · 39.3.2 Local Production and Monitoring](../03-required-capstones/02-local-production-and-monitoring.md#local-production-and-monitoring)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-4)

<!-- learning-navigation: end 39.4 top -->

</details>

<a id="lesson-39-4-part-1"></a>

<p class="lesson-band"><strong>Topic 39.4 / Steps 1–3 · Specialization Projects</strong></p>

<a id="lesson-39-4-step-1"></a>

## 1. Introduction: build intuition

Moving to speech needs recordings, reference transcripts or labels, and appropriate metrics. What changes when transferring a forecasting project?

A specialization project must document its new source of observations and its evaluation unit before adding a new modality.

<a id="lesson-39-4-step-2"></a>

## 2. What it is and why it matters

A specialization project should identify an assumption that fails in a new setting. A one-day forecast is useless if a site needs a three-day replenishment lead. Compare forecast horizon with the decision lead before tuning.

**In the shared project.** A capstone combines previously learned skills in one project. Evidence of mastery includes a manual calculation, a working program, a check on new input and an account of the result's limits.

<a id="lesson-39-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the capstone to demonstrate transfer to a fresh case. If the check fails, revisit the specific skill it exposed before increasing the project scope.

Choose a specialization project with domain-appropriate observations, baseline and evaluation.

<a id="lesson-39-4-part-2"></a>

<p class="lesson-band"><strong>Topic 39.4 / Steps 4–5 · Work it out · Identify what changes and what stays comparable in a domain capstone</strong></p>

<a id="lesson-39-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![horizon = 1 gives 2 uncovered days.](../../assets/figures/39-mastery-assessments-and-capstones/04-specialization-projects/figures/39-4.png)

Follow the input into the calculation. Coverage is a feasibility criterion. Measure accuracy at the required lead on successive forecast origins.

<a id="lesson-39-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Moving to speech needs recordings, reference transcripts or labels, and appropriate metrics. Use this case to identify what changes and what stays comparable in a domain capstone.

**Worked reasoning.** Keep the explicit split, baseline and repeatable run that made the tabular comparison checkable.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 39.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>horizon</code> | <code>1</code> |
| Line 2 · <code>lead</code> | <code>3</code> |
| Terminal · final line | <code>2 uncovered days</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 39-mastery-assessments-and-capstones/04-specialization-projects/examples/39-4.py`. [Open the script](examples/39-4.py).

```python
horizon = 1
lead=3
print(max(0,lead-horizon),'uncovered days')
```

Expected output

```text
2 uncovered days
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

<a id="lesson-39-4-part-3"></a>

<p class="lesson-band"><strong>Topic 39.4 / Steps 6–7 · Model and app · Which observations and evaluation units must a new specialization supply?</strong></p>

<a id="lesson-39-4-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A specialization project must document its new source of observations and its evaluation unit before adding a new modality.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-39-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

A specialization project must document its new source of observations and its evaluation unit before adding a new modality.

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

<a id="quiz-39-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `horizon` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-4.md) · [Fresh retry](practice/39-4.md). Move on when you can justify your output on a new case.

- [39.4.1 Demonstrate Transfer in a Chosen Domain](01-demonstrate-transfer-in-a-chosen-domain.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-39-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A specialization project must document its new source of observations and its evaluation unit before adding a new modality.

**Check your understanding.** Which observations and evaluation units must a new specialization supply?

**Try it.** For a speech specialization, what must replace the tabular fixture while preserving the original project’s evaluation discipline?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-39-4)

**You’re ready to continue when you can identify what changes and what stays comparable in a domain capstone** on the closing exercise and explain how you checked your answer.

**Next unit.** [39.4.1 · Demonstrate Transfer in a Chosen Domain](01-demonstrate-transfer-in-a-chosen-domain.md#demonstrate-transfer-in-a-chosen-domain). There you will state what a small transfer experiment supports when a candidate ties its baseline.

<!-- learning-navigation: start 39.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 9 of 10 in this chapter**
> 📍 Course step 566 of 579 · Current lesson 39.4
>
> **[Next → 39.4.1 Demonstrate Transfer in a Chosen Domain](01-demonstrate-transfer-in-a-chosen-domain.md#demonstrate-transfer-in-a-chosen-domain)**
>
> [← Previous · 39.3.2 Local Production and Monitoring](../03-required-capstones/02-local-production-and-monitoring.md#local-production-and-monitoring)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-4)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/04-specialization-projects/figures/39-4.png)

<!-- learning-navigation: end 39.4 bottom -->
