<!-- node-id: 13; role: chapter -->
# Learn with scarce labels and reusable representations

**By the end of this unit, you can design a label-scarce experiment while preserving genuine outcomes for evaluation.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 13.1 | Topic | [Learn with a small labeled subset](01-semi-supervised/README.md#learn-with-a-small-labeled-subset) |
| 13.2 | Topic | [Create supervision from the input itself](02-self-supervised/README.md#create-supervision-from-the-input-itself) |
| 13.3 | Topic | [Decide which scarce labels to acquire](03-related-settings/README.md#decide-which-scarce-labels-to-acquire) |

[Companion files, figures and worked solutions](../docs/companion-files/13.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Learn with scarce labels and reusable representations](#lesson-13-part-1) · [2. Work it out · Design a label-scarce experiment while preserving genuine outcomes for evaluation](#lesson-13-part-2) · [3. Model and app · What can a call with a hidden outcome still contribute?](#lesson-13-part-3) · [Practice and answers](#lesson-13-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 1 of 14 in this chapter**
> 📍 Course step 242 of 579 · Current chapter overview 13
>
> **[Next → 13.1 Learn with a small labeled subset](01-semi-supervised/README.md#learn-with-a-small-labeled-subset)**
>
> [← Previous · 12.6 Select the unsupervised task before the algorithm](../12-unsupervised-learning/06-algorithm-summary/README.md#select-the-unsupervised-task-before-the-algorithm)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 13 top -->

</details>

<a id="lesson-13-part-1"></a>

<p class="lesson-band"><strong>Chapter 13 / Steps 1–3 · Learn with scarce labels and reusable representations</strong></p>

<a id="lesson-13-step-1"></a>

## 1. Introduction: build intuition

Suppose only half the customers' call outcomes had arrived. What could the other input records still teach you?

There are 48 training customers with two opportunities each. Reveal only the first outcome for every customer. How many outcomes are visible?

<a id="lesson-13-step-2"></a>

## 2. What it is and why it matters

A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

**Chapter guide and learning sequence**

> [!NOTE]
> When human labels are costly, decide which information unlabeled examples can legitimately supply. Begin with the [split and leakage chapter](../09-data-splitting-validation-strategy-and-data-leakage/README.md) and [loss/gradient foundations](../02-mathematical-foundations/README.md). Classical examples run on CPU with NumPy 2.2.3 and scikit-learn 1.6.1. Deep-method examples calculate loss or update contracts without downloading models.

1. [Semi-supervised learning](01-semi-supervised/README.md). Examine assumptions, label sharing, consistency and continuous pseudo-labels.
2. [Self-supervised learning](02-self-supervised/README.md). Construct pretext targets, compare representations and fit a frozen-feature head.
3. [Related settings](03-related-settings/README.md). Choose labels, evaluate before incremental updates, aggregate client updates and compare a curriculum.

Thirteen instructional units have their own example, local diagram, executable code, practical task, separate key and retry. Study estimate is four to six hours. At the checkpoint, compare labeled-only regression with contaminated pseudo-targets, explain one augmentation failure, and prove that a stream prediction precedes its label update. Keep budgets and final examples fixed. Reattempt with the supplied fresh cases tomorrow.

[Sources](sources.md) · [Review and scope](review.md) · [Home](../README.md)

<a id="lesson-13-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Use label-scarce methods when unlabeled inputs are available and the evaluation still has independent observed outcomes.

Imagine knowing the outcome of just one call per customer.

Only observed training outcomes can supervise the classifier directly. The masking exercise hides labels in memory; its purpose is to test assumptions about learning from partial information.

<a id="lesson-13-part-2"></a>

<p class="lesson-band"><strong>Chapter 13 / Steps 4–5 · Work it out · Design a label-scarce experiment while preserving genuine outcomes for evaluation</strong></p>

<a id="lesson-13-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

One customer contributes a first and a second opportunity. Hiding an outcome for practice must leave it distinct from a recorded zero.

<a id="lesson-13-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Hide selected training answers on a copy. Use this case to design a label-scarce experiment while preserving genuine outcomes for evaluation.

**Worked reasoning.** Mark which were hidden and keep the held-out true outcomes separate from any guessed labels.

**Work it through on paper.** There are 48 visible and 48 deliberately hidden outcomes. Keep those hidden values out of fitting. They can later tell you whether the method’s guessed labels were useful.

**Manual calculation or check.** For this constructed experiment reveal the first of each customer's two labels. This leaves 48 visible and 48 hidden labels, with all 96 input rows still present. Fourteen of the visible outcomes are positive.

From the course folder run `python projects/pre-call/course_cases.py labels`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (labels)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `visible_labels` = `48`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    visible = [r for r in train if r["call_id"].endswith("-0")]
    print(len(visible), len(train) - len(visible))
    print(sum(r["subscribed_within_7d"] for r in visible))

<a id="lesson-13-part-3"></a>

<p class="lesson-band"><strong>Chapter 13 / Steps 6–7 · Model and app · What can a call with a hidden outcome still contribute?</strong></p>

<a id="lesson-13-step-6"></a>

## 6. Show how to apply the concept to a model

Only observed training outcomes can supervise the classifier directly. The masking exercise hides labels in memory; its purpose is to test assumptions about learning from partial information.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-step-7"></a>

## 7. Show the complete client-application-to-model flow

You can still inspect the second call's inputs while withholding its answer.

The form accepts predictors only. The actual seven-day outcome is recorded later and cannot be supplied as a substitute for an input.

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

<a id="lesson-13-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Imagine knowing the outcome of just one call per customer. You can still inspect the second call's inputs while withholding its answer.

**Check your understanding.** What can a call with a hidden outcome still contribute?

**Try it.** Cover one of the two training outcomes for every customer. How can you evaluate a label-scarce method without pretending those missing labels were observed?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-13)

**You’re ready to continue when you can design a label-scarce experiment while preserving genuine outcomes for evaluation** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.1 · Semi-Supervised Learning](01-semi-supervised/README.md#learn-with-a-small-labeled-subset). There you will distinguish a guessed training label from a verified outcome.

<!-- learning-navigation: start 13 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 1 of 14 in this chapter**
> 📍 Course step 242 of 579 · Current chapter overview 13
>
> **[Next → 13.1 Learn with a small labeled subset](01-semi-supervised/README.md#learn-with-a-small-labeled-subset)**
>
> [← Previous · 12.6 Select the unsupervised task before the algorithm](../12-unsupervised-learning/06-algorithm-summary/README.md#select-the-unsupervised-task-before-the-algorithm)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 13 bottom -->
