<!-- node-id: 8; role: chapter -->
# Feature engineering and feature selection

**By the end of this unit, you can turn the available call fields into an ordered row a model can use.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 8.1 | Topic | [Turn category names into model inputs](01-categorical-encoding/README.md#turn-category-names-into-model-inputs) |
| 8.2 | Topic | [Choose a scale in the fitting partition](02-scaling-and-transformation/README.md#choose-a-scale-in-the-fitting-partition) |
| 8.3 | Topic | [Build a feature that exists at prediction time](03-feature-construction/README.md#build-a-feature-that-exists-at-prediction-time) |
| 8.4 | Topic | [Select a transformation for the task contract](04-choose-a-transformation/README.md#select-a-transformation-for-the-task-contract) |
| 8.5 | Topic | [Keep a feature only for a stated reason](05-feature-selection/README.md#keep-a-feature-only-for-a-stated-reason) |
| 8.6 | Topic | [Reduce dimensions without using future outcomes](06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes) |
| 8.7 | Topic | [Keep preprocessing and prediction together](07-pipelines/README.md#keep-preprocessing-and-prediction-together) |

[Companion files, figures and worked solutions](../docs/companion-files/08.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A feature is an input to a model. A transformation expresses that input in a form the model can use. [Revisit 7 · Data Cleaning and Preprocessing](../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing).

<!-- unit-reading-map -->

**In this unit**

[1. Feature engineering and feature selection](#lesson-8-part-1) · [2. Work it out · Turn the available call fields into an ordered row a model can use](#lesson-8-part-2) · [3. Model and app · Why does the model use three numbers when the form supplies two features?](#lesson-8-part-3) · [Practice and answers](#lesson-8-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 1 of 31 in this chapter**
> 📍 Course step 136 of 579 · Current chapter overview 8
>
> **[Next → 8.1 Turn category names into model inputs](01-categorical-encoding/README.md#turn-category-names-into-model-inputs)**
>
> [← Previous · 7.6.1 Check the probability behind a high alert count](../07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/01-check-probabilities-after-resampling.md#check-the-probability-behind-a-high-alert-count)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 8 top -->

</details>

<a id="lesson-8-part-1"></a>

<p class="lesson-band"><strong>Chapter 8 / Steps 1–3 · Feature engineering and feature selection</strong></p>

<a id="lesson-8-step-1"></a>

## 1. Introduction: build intuition

You know the past contact count and planned channel. How should a program turn those two facts into numbers it can learn from?

How could a fitted rule distinguish email from phone using numbers?

<a id="lesson-8-step-2"></a>

## 2. What it is and why it matters

Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

**Chapter guide and learning sequence**

> [!NOTE]
> How does a raw order become the exact input expected by a fitted model? This chapter encodes categories, rescales measurements, creates point-in-time features, selects columns and verifies the inference representation after reload. Every learned rule is fitted on permitted training data and then reused on the query.

Complete Python arrays/tables, Chapter 4 learning boundaries and the Chapter 40 cleaning workflow first. Model-based selection examples also benefit from the later modeling/validation chapters and can be revisited as a second pass. Work through each topic’s own example before its sections. Begin with category and scaling arithmetic. Read the source record for tested versions and advanced scope limits.

- [8.1 — Turn category names into model inputs](01-categorical-encoding/README.md)
- [8.2 — Choose a scale in the fitting partition](02-scaling-and-transformation/README.md)
- [8.3 — Build a feature that exists at prediction time](03-feature-construction/README.md)
- [8.4 — Select a transformation for the task contract](04-choose-a-transformation/README.md)
- [8.5 — Keep a feature only for a stated reason](05-feature-selection/README.md)
- [8.6 — Reduce dimensions without using future outcomes](06-dimensionality-reduction/README.md)
- [8.7 — Keep preprocessing and prediction together](07-pipelines/README.md)

## Chapter checkpoint

Take a later order with missing item count and a new service category. State the saved numeric replacement, the encoding order, the unknown-category policy and the transformed schema. Run 8.7.1, then use 8.7 to prove a trusted reloaded artifact gives the same prediction. Show that a later extreme never changes the fitted scaler. Explain why a useful transformation can still discard information and why selecting it requires development evidence.

You are ready when your output, schema and explanation agree with the separate answers and you can do the retry without them. Revisit 8.1.1, 8.2.1 or 8.7.1 when a name, boundary or feature-order mismatch causes trouble. Record the attempt in your progress log and try another case after a delay.

[Continue to splitting and validation](../09-data-splitting-validation-strategy-and-data-leakage/README.md) · [Course home](../README.md) · [All chapters](../docs/chapters.md) · [Sources](sources.md) · [Review evidence](evidence/review.md)

<a id="lesson-8-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Transform information that exists at prediction time. If the raw observation is unavailable or invalid, address that before choosing a numerical representation.

Engineer features before fitting a candidate and reproduce the exact representation at serving time.

Build representations using facts available before contact and preserve their column order for deployment.

The classifier concatenates the standardized count and ordered indicators. A different representation changes what a given coefficient multiplies and would need its own fitted artifact.

<a id="lesson-8-part-2"></a>

<p class="lesson-band"><strong>Chapter 8 / Steps 4–5 · Work it out · Turn the available call fields into an ordered row a model can use</strong></p>

<a id="lesson-8-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

<a id="lesson-8-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Label three slots prepared count, email and phone. Use this case to turn the available call fields into an ordered row a model can use.

**Worked reasoning.** For an email call mark the last two 1 and 0. Put the prepared count in the first slot.

**Work it through on paper.** With the fixed order email first and phone second, email becomes (1, 0) and phone becomes (0, 1). The channel keeps its meaning only if training and serving use the same order.

**Manual calculation or check.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

<a id="lesson-8-part-3"></a>

<p class="lesson-band"><strong>Chapter 8 / Steps 6–7 · Model and app · Why does the model use three numbers when the form supplies two features?</strong></p>

<a id="lesson-8-step-6"></a>

## 6. Show how to apply the concept to a model

The classifier concatenates the standardized count and ordered indicators. A different representation changes what a given coefficient multiplies and would need its own fitted artifact.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-step-7"></a>

## 7. Show the complete client-application-to-model flow

Build representations using facts available before contact and preserve their column order for deployment.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-8-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Build representations using facts available before contact and preserve their column order for deployment.

**Check your understanding.** Why does the model use three numbers when the form supplies two features?

**Try it.** For one prior contact and planned email, list the model input names in saved order. Why does that order matter?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-8)

**You’re ready to continue when you can turn the available call fields into an ordered row a model can use** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.1 · Encoding Categorical Data](01-categorical-encoding/README.md#turn-category-names-into-model-inputs). There you will explain how to represent a category without inventing numerical distance.

<!-- learning-navigation: start 8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 1 of 31 in this chapter**
> 📍 Course step 136 of 579 · Current chapter overview 8
>
> **[Next → 8.1 Turn category names into model inputs](01-categorical-encoding/README.md#turn-category-names-into-model-inputs)**
>
> [← Previous · 7.6.1 Check the probability behind a high alert count](../07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/01-check-probabilities-after-resampling.md#check-the-probability-behind-a-high-alert-count)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 8 bottom -->
