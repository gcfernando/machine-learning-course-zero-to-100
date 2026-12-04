<!-- node-id: 30.2.5; role: section -->
# Iris Dataset

**By the end of this unit, you can choose an evaluation that matches a multiclass prediction task.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → [30.2 Tabular Classification Datasets](README.md#tabular-classification-datasets) → 30.2.5 Iris Dataset

**Build on the parent lesson.** [30.2 · Tabular Classification Datasets](README.md#tabular-classification-datasets) introduces how to compare accuracy with positive-class recall on an imbalanced task.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Iris Dataset](#lesson-30-2-5-part-1) · [2. Work it out · Choose an evaluation that matches a multiclass prediction task](#lesson-30-2-5-part-2) · [3. Model and app · How does a measured flower length differ from a channel indicator?](#lesson-30-2-5-part-3) · [Practice and answers](#lesson-30-2-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 9 of 22 in this chapter**
> 📍 Course step 473 of 579 · Current lesson 30.2.5
>
> **[Next → 30.3 Tabular Regression Datasets](../03-tabular-regression-datasets/README.md#tabular-regression-datasets)**
>
> [← Previous · 30.2.4 Heart Disease Dataset](04-heart-disease-dataset.md#heart-disease-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2-5)

<!-- learning-navigation: end 30.2.5 top -->

</details>

<a id="lesson-30-2-5-part-1"></a>

<p class="lesson-band"><strong>Section 30.2.5 / Steps 1–3 · Iris Dataset</strong></p>

<a id="lesson-30-2-5-step-1"></a>

## 1. Introduction: build intuition

A flower model can confuse one species with another. Can a classifier distinguish three flower species?

A flower measurement carries length units while a channel indicator takes values zero and one.

<a id="lesson-30-2-5-step-2"></a>

## 2. What it is and why it matters

Iris includes four flower measurements and three species. Compute one input feature in centimetres and classify a held-out flower in the fuller local lab. Keep the final test rows separate from preprocessing and selection. Check errors by species.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-2-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Use a multiclass example to practice label mappings and per-class errors rather than one positive-class cutoff.

<a id="lesson-30-2-5-part-2"></a>

<p class="lesson-band"><strong>Section 30.2.5 / Steps 4–5 · Work it out · Choose an evaluation that matches a multiclass prediction task</strong></p>

<a id="lesson-30-2-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

**Miniature example.**

![petal_cm = 1.4 gives 14.0 mm.](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-5.png)

Follow the input into the calculation. The classifier expects the same units during training and inference. A tenfold unit change can produce plausible-looking errors.

<a id="lesson-30-2-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A flower model can confuse one species with another. Use this case to choose an evaluation that matches a multiclass prediction task.

**Worked reasoning.** Tabulate the reference and predicted species so the reader can see which classes are confused.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.2.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>petal_cm</code> | <code>1.4</code> |
| Terminal · final line | <code>14.0 mm</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2-5.py`. [Open the script](examples/30-2-5.py).

```python
petal_cm = 1.4
print(round(petal_cm*10,1),'mm')
```

Expected output

```text
14.0 mm
```

<details markdown="1"><summary>Shared project comparison · representation</summary>

**Hand check on the call records.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

</details>

<a id="lesson-30-2-5-part-3"></a>

<p class="lesson-band"><strong>Section 30.2.5 / Steps 6–7 · Model and app · How does a measured flower length differ from a channel indicator?</strong></p>

<a id="lesson-30-2-5-step-6"></a>

## 6. Show how to apply the concept to a model

A flower measurement carries length units while a channel indicator takes values zero and one. Preserve the meaning of each feature axis.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-2-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Preserve the meaning of each feature axis.

The browser submits a raw count and a name. The model's numeric array is constructed on the server in saved order, so the user need not know which position denotes email.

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

<a id="quiz-30-2-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `petal_cm` to `4.7`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2-5.md) · [Fresh retry](practice/30-2-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-30-2-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A flower measurement carries length units while a channel indicator takes values zero and one. Preserve the meaning of each feature axis.

**Check your understanding.** How does a measured flower length differ from a channel indicator?

**Try it.** A flower classifier can predict one of several species. How would its evaluation differ from measuring subscription probability error?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-2-5)

**You’re ready to continue when you can choose an evaluation that matches a multiclass prediction task** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.3 · Tabular Regression Datasets](../03-tabular-regression-datasets/README.md#tabular-regression-datasets). There you will interpret a numerical prediction error in the target’s units.

<!-- learning-navigation: start 30.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 9 of 22 in this chapter**
> 📍 Course step 473 of 579 · Current lesson 30.2.5
>
> **[Next → 30.3 Tabular Regression Datasets](../03-tabular-regression-datasets/README.md#tabular-regression-datasets)**
>
> [← Previous · 30.2.4 Heart Disease Dataset](04-heart-disease-dataset.md#heart-disease-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2-5)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-5.png)

<!-- learning-navigation: end 30.2.5 bottom -->
