<!-- node-id: 9.3; role: topic -->
# Rotate development folds while preserving the contract
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → 9.3 Cross-Validation

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 9.3.1 | Section | [Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes) |
| 9.3.2 | Section | [Respect group and time structure](02-respect-group-and-time-structure.md#respect-group-and-time-structure) |
| 9.3.3 | Section | [Keep candidate selection inside nested validation](03-keep-candidate-selection-inside-nested-validation.md#keep-candidate-selection-inside-nested-validation) |
| 9.3.4 | Section | [Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim) |
| 9.3.5 | Section | [Distinguish future existing and new customers](05-distinguish-future-existing-and-new-customers.md#distinguish-future-existing-and-new-customers) |
| 9.3.6 | Section | [Weight evaluation for the intended population](06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

<!-- unit-reading-map -->

**In this unit**

[1. Rotate development folds while preserving the contract](#lesson-9-3-part-1) · [2. Rotate development folds while preserving the contract](#lesson-9-3-part-2) · [3. Which rows can estimate preprocessing in any of the three folds?](#lesson-9-3-part-3) · [Practice and answers](#lesson-9-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 6 of 17 in this chapter**
> 📍 Course step 172 of 579 · Current lesson 9.3
>
> **[Next → 9.3.1 Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes)**
>
> [← Previous · 9.2.2 Stratify when class proportions matter](../02-hold-out/02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3)

<!-- learning-navigation: end 9.3 top -->

</details>

<a id="lesson-9-3-part-1"></a>

<p class="lesson-band"><strong>Topic 9.3 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-9-3-step-1"></a>

## 1. Introduction: build intuition

How can each development record be checked once?

Generate out-of-fold predictions to compare candidate families within development.

<a id="lesson-9-3-step-2"></a>

## 2. What it is and why it matters

Divide six records into three folds of two. Train on four and predict the two held out; rotate until each record has one out-of-fold prediction. This tests a training procedure on less than the full dataset. Fit each preprocessing rule anew inside its fitting fold.

The same fold results can select a candidate, but then they provide optimistic evidence for that selected candidate's performance. Nested validation or a separate final set addresses that selection step. Store fold assignments and report per-fold denominators. Dependencies mean fold scores are not automatically independent samples for a simple confidence interval.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-3-step-3"></a>

## 3. When and where to use it

Rotate validation groups for development comparisons and keep all observations of a held-out customer together.

<a id="lesson-9-3-part-2"></a>

<p class="lesson-band"><strong>Topic 9.3 / Steps 4–5 · Rotate development folds while preserving the contract</strong></p>

<a id="lesson-9-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Both outcomes occur for the same two email features. A candidate that memorizes people can look stronger if their calls leak across folds.

![Each point gives one candidate’s held-out probability error](../../assets/figures/pre-call/candidate-errors.png)

*Each point gives one candidate’s held-out probability error.*

**Miniature example.**

![6 development records. 3 held-out pairs. Each record predicted once. Fit transforms inside each fold.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 9.3.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>[2, 3, 4, 5] [0, 1]</code> |
| Terminal · final line | <code>[0, 1, 2, 3] [4, 5]</code> |

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.py`.

```python
from sklearn.model_selection import KFold
seen = []
for train, valid in KFold(n_splits=3).split(range(6)):
    print(train.tolist(), valid.tolist())
    assert set(train).isdisjoint(valid)
    seen.extend(valid.tolist())
assert sorted(seen) == list(range(6))
```

Expected output

```text
[2, 3, 4, 5] [0, 1]
[0, 1, 4, 5] [2, 3]
[0, 1, 2, 3] [4, 5]
```

**Read the result.** Read each line as fitting indices followed by validation indices. Across the three right-hand lists, every index from zero through five appears exactly once.

<details markdown="1"><summary>Shared project comparison · candidates</summary>

**Hand check on the call records.** Partition the first 48 customers into three held-out groups of 16. In each round fit on 32 customers (64 calls), score the other 32 calls, and pool the 96 held-out predictions. Smaller mean squared probability error is better.

From the course folder run `python projects/pre-call/course_cases.py candidates`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (candidates)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    trial = run(["candidates"])["candidates"]
    print(trial["customers"], trial["folds"], trial["held_out_predictions_each"])
    for name, error in sorted(trial["brier"].items(), key=lambda item: item[1]):
        print(name, error)

</details>

<a id="lesson-9-3-part-3"></a>

<p class="lesson-band"><strong>Topic 9.3 / Steps 6–7 · Which rows can estimate preprocessing in any of the three folds?</strong></p>

<a id="lesson-9-3-step-6"></a>

## 6. Show how to apply the concept to a model

Only that fold’s fitting rows. The example creates and fits a fresh complete pipeline each time.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Generate out-of-fold predictions to compare candidate families within development.

The client uses the one approved model version. Candidate predictions from the classroom comparison do not replace the live model or change the request schema.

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

<a id="quiz-9-3"></a>

## Practical quiz

> [!TIP]
> Use n_splits=2. How many records fit and validate in each fold? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.md) · [Fresh retry](practice/9.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [9.3.1 Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md)
- [9.3.2 Respect group and time structure](02-respect-group-and-time-structure.md)
- [9.3.3 Keep candidate selection inside nested validation](03-keep-candidate-selection-inside-nested-validation.md)
- [9.3.4 Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md)
- [9.3.5 Distinguish future existing and new customers](05-distinguish-future-existing-and-new-customers.md)
- [9.3.6 Weight evaluation for the intended population](06-weight-evaluation-for-the-intended-population.md)

<a id="lesson-9-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Generate out-of-fold predictions to compare candidate families within development.

**Check your understanding.** Which rows can estimate preprocessing in any of the three folds?

**Try it.** With three equal validation groups covering 48 training customers, how many customers are held out per round?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-3)

**Continue.** [9.3.1 · Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes). Choose ordinary, stratified, grouped or time-based folds according to what would constitute a genuinely new case.

<!-- learning-navigation: start 9.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 6 of 17 in this chapter**
> 📍 Course step 172 of 579 · Current lesson 9.3
>
> **[Next → 9.3.1 Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes)**
>
> [← Previous · 9.2.2 Stratify when class proportions matter](../02-hold-out/02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.png)

<!-- learning-navigation: end 9.3 bottom -->
