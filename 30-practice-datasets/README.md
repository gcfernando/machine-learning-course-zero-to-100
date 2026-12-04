<!-- node-id: 30; role: chapter -->
# Practice Datasets

**By the end of this unit, you can check whether a second dataset supports the same prediction question.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 30.1 | Topic | [How to Use These Datasets](01-how-to-use-these-datasets/README.md#how-to-use-these-datasets) |
| 30.2 | Topic | [Tabular Classification Datasets](02-tabular-classification-datasets/README.md#tabular-classification-datasets) |
| 30.3 | Topic | [Tabular Regression Datasets](03-tabular-regression-datasets/README.md#tabular-regression-datasets) |
| 30.4 | Topic | [Image Datasets](04-image-datasets/README.md#image-datasets) |
| 30.5 | Topic | [Unsupervised Learning Datasets](05-unsupervised-learning-datasets/README.md#unsupervised-learning-datasets) |
| 30.6 | Topic | [Data Cleaning Practice Datasets](06-data-cleaning-practice-datasets/README.md#data-cleaning-practice-datasets) |
| 30.7 | Topic | [Additional Datasets by Domain](07-additional-datasets-by-domain/README.md#additional-datasets-by-domain) |

[Companion files, figures and worked solutions](../docs/companion-files/30.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Practice Datasets](#lesson-30-part-1) · [2. Work it out · Check whether a second dataset supports the same prediction question](#lesson-30-part-2) · [3. Model and app · Which facts would you document before deciding to use a named dataset?](#lesson-30-part-3) · [Practice and answers](#lesson-30-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 1 of 22 in this chapter**
> 📍 Course step 465 of 579 · Current chapter overview 30
>
> **[Next → 30.1 How to Use These Datasets](01-how-to-use-these-datasets/README.md#how-to-use-these-datasets)**
>
> [← Previous · 29.4 Profile cost per useful result](../29-distributed-and-scalable-machine-learning/04-efficiency/README.md#profile-cost-per-useful-result)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 30 top -->

</details>

<a id="lesson-30-part-1"></a>

<p class="lesson-band"><strong>Chapter 30 / Steps 1–3 · Practice Datasets</strong></p>

<a id="lesson-30-step-1"></a>

## 1. Introduction: build intuition

Two spreadsheets both promise a classification problem. Before choosing one, ask what a row represents, what was recorded and when the answer became known.

The dataset contains a customer ID, a call ID and a subscription flag. Which one identifies a single observation?

<a id="lesson-30-step-2"></a>

## 2. What it is and why it matters

A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

**Chapter guide and learning sequence**

> [!NOTE]
> Trace each of the 13 original dataset categories into a concrete learning exercise. The small numeric examples are original offline fixtures. The Iris lab uses the actual bundled dataset. Files or credentials for externally hosted datasets are optional.

- [30.1 How to Use These Datasets](01-how-to-use-these-datasets/README.md)
- [30.1.1 Specify and Verify a Dataset Card](01-how-to-use-these-datasets/01-specify-and-verify-a-dataset-card.md)
- [30.2 Tabular Classification Datasets](02-tabular-classification-datasets/README.md)
- [30.2.1 Titanic Dataset](02-tabular-classification-datasets/01-titanic-dataset.md)
- [30.2.2 UCI Adult Income Dataset](02-tabular-classification-datasets/02-uci-adult-income-dataset.md)
- [30.2.3 Bank Marketing Dataset](02-tabular-classification-datasets/03-bank-marketing-dataset.md)
- [30.2.4 Heart Disease Dataset](02-tabular-classification-datasets/04-heart-disease-dataset.md)
- [30.2.5 Iris Dataset](02-tabular-classification-datasets/05-iris-dataset.md)
- [30.3 Tabular Regression Datasets](03-tabular-regression-datasets/README.md)
- [30.3.1 Salary and Experience Dataset](03-tabular-regression-datasets/01-salary-and-experience-dataset.md)
- [30.3.2 House Prices Dataset (Ames, Iowa)](03-tabular-regression-datasets/02-house-prices-dataset-ames-iowa.md)
- [30.3.3 Boston Housing Dataset (Deprecated) → California Housing](03-tabular-regression-datasets/03-boston-housing-dataset-deprecated-california-housing.md)
- [30.3.4 Wine Quality Dataset](03-tabular-regression-datasets/04-wine-quality-dataset.md)
- [30.4 Image Datasets](04-image-datasets/README.md)
- [30.4.1 MNIST Dataset](04-image-datasets/01-mnist-dataset.md)
- [30.4.2 Fashion-MNIST](04-image-datasets/02-fashion-mnist.md)
- [30.5 Unsupervised Learning Datasets](05-unsupervised-learning-datasets/README.md)
- [30.5.1 Customer Segmentation Dataset](05-unsupervised-learning-datasets/01-customer-segmentation-dataset.md)
- [30.6 Data Cleaning Practice Datasets](06-data-cleaning-practice-datasets/README.md)
- [30.6.1 Google Play Store Apps Dataset](06-data-cleaning-practice-datasets/01-google-play-store-apps-dataset.md)
- [30.7 Additional Datasets by Domain](07-additional-datasets-by-domain/README.md)

[Run an actual Iris baseline and classifier](iris.py) · [Original 13-category source map](../docs/original-notes.md) · [Synthetic Bank Marketing capstone](../projects/pre-call/README.md).

## Sources and review

[UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) · [UCI Iris](https://archive.ics.uci.edu/dataset/53/iris) · [California Housing documentation](https://scikit-learn.org/stable/datasets/real_world.html) · [Fashion-MNIST authors](https://github.com/zalandoresearch/fashion-mnist).

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

[📚 Dataset source cards and the verified Bank Marketing snapshot](source-cards.md)

<a id="lesson-30-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Choose a practice dataset by its observation unit, target and serving contract before comparing model results.

A dataset name rarely tells you what one row means.

Use the worked miniature below when you need the technique's original input type. In the shared application, first check whether the required measurements exist.

<a id="lesson-30-part-2"></a>

<p class="lesson-band"><strong>Chapter 30 / Steps 4–5 · Work it out · Check whether a second dataset supports the same prediction question</strong></p>

<a id="lesson-30-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

<a id="lesson-30-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Compare what one row represents, what is known at decision time and what counts as a positive outcome. Use this case to check whether a second dataset supports the same prediction question.

**Worked reasoning.** Matching column names alone cannot align different tasks.

**Work it through on paper.** Use the call ID for an individual opportunity. The customer ID can occur on another row, and the flag is the target. Choosing the wrong row unit changes both counts and split boundaries.

**Manual calculation or check.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../projects/pre-call/course_cases.py)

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

<a id="lesson-30-part-3"></a>

<p class="lesson-band"><strong>Chapter 30 / Steps 6–7 · Model and app · Which facts would you document before deciding to use a named dataset?</strong></p>

<a id="lesson-30-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A dataset name rarely tells you what one row means. Write the prediction time, units and target before opening a model library.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-step-7"></a>

## 7. Show the complete client-application-to-model flow

Write the prediction time, units and target before opening a model library.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-30-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A dataset name rarely tells you what one row means. Write the prediction time, units and target before opening a model library.

**Check your understanding.** Which facts would you document before deciding to use a named dataset?

**Try it.** Before using a new dataset with the call project, what three definitions must agree for a meaningful comparison?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-30)

**You’re ready to continue when you can check whether a second dataset supports the same prediction question** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.1 · How to Use These Datasets](01-how-to-use-these-datasets/README.md#how-to-use-these-datasets). There you will describe a dataset using both its rows and the entities behind them.

<!-- learning-navigation: start 30 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 1 of 22 in this chapter**
> 📍 Course step 465 of 579 · Current chapter overview 30
>
> **[Next → 30.1 How to Use These Datasets](01-how-to-use-these-datasets/README.md#how-to-use-these-datasets)**
>
> [← Previous · 29.4 Profile cost per useful result](../29-distributed-and-scalable-machine-learning/04-efficiency/README.md#profile-cost-per-useful-result)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 30 bottom -->
