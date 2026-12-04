<!-- node-id: 31; role: chapter -->
# Practical Projects and Real-World Applications

**By the end of this unit, you can assemble evidence that lets another learner repeat one complete project.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 31.1 | Topic | [Beginner Projects](01-beginner-projects/README.md#beginner-projects) |
| 31.2 | Topic | [Intermediate Projects](02-intermediate-projects/README.md#intermediate-projects) |
| 31.3 | Topic | [Advanced / Production Projects](03-advanced-production-projects/README.md#advanced-production-projects) |
| 31.4 | Topic | [Real-World Application Areas](04-real-world-application-areas/README.md#real-world-application-areas) |
| 31.5 | Topic | [Building a Portfolio and Professional Practice](05-building-a-portfolio-and-professional-practice/README.md#building-a-portfolio-and-professional-practice) |

[Companion files, figures and worked solutions](../docs/companion-files/31.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A baseline is a simple reference method. A repeatable project includes the inputs, runnable steps, outputs and a defined comparison. [Revisit 10.1 · Baselines](../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Practical Projects and Real-World Applications](#lesson-31-part-1) · [2. Work it out · Assemble evidence that lets another learner repeat one complete project](#lesson-31-part-2) · [3. Model and app · What evidence would let another learner challenge your project result?](#lesson-31-part-3) · [Practice and answers](#lesson-31-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 31 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 31 · 1 of 7 in this chapter**
> 📍 Course step 487 of 579 · Current chapter overview 31
>
> **[Next → 31.1 Beginner Projects](01-beginner-projects/README.md#beginner-projects)**
>
> [← Previous · 30.7 Additional Datasets by Domain](../30-practice-datasets/07-additional-datasets-by-domain/README.md#additional-datasets-by-domain)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 31 top -->

</details>

<a id="lesson-31-part-1"></a>

<p class="lesson-band"><strong>Chapter 31 / Steps 1–3 · Practical Projects and Real-World Applications</strong></p>

<a id="lesson-31-step-1"></a>

## 1. Introduction: build intuition

Another learner wants to run your project and decide whether its predictions are any good. Which files and comparisons would let them do that?

Another learner reports a better model. Which comparison would let you reproduce that claim?

<a id="lesson-31-step-2"></a>

## 2. What it is and why it matters

A project connects one decision to a dataset, a repeatable procedure, an evaluation and a usable result. Its evidence should identify the exact inputs, method and outcome someone else can check.

**Chapter guide and learning sequence**

> [!NOTE]
> Build a portfolio entry around one decision, its evidence and its limits. Begin with the five-order rule and progress to the same frozen model served locally.

- [31.1 Beginner Projects](01-beginner-projects/README.md)
- [31.2 Intermediate Projects](02-intermediate-projects/README.md)
- [31.3 Advanced / Production Projects](03-advanced-production-projects/README.md)
- [31.4 Real-World Application Areas](04-real-world-application-areas/README.md)
- [31.5 Building a Portfolio and Professional Practice](05-building-a-portfolio-and-professional-practice/README.md)
- [31.5.1 Document Portfolio Evidence](05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md)

[Beginner order exercise](../32-getting-started-from-zero/README.md) · [Decision project](../projects/pre-call/model.md) · [Local service](../projects/pre-call/serving.md). Independent portfolio review remains pending.

## Sources and review

Original supplied curriculum Chapter 31; the linked project's versioned fixtures and execution evidence supply first-hand examples.

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

<a id="lesson-31-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Build the smallest project that tests your claim. Add deployment or monitoring work when the claim requires evidence about operational behavior.

Choose a project small enough for a learner to reproduce the complete evidence chain from records to displayed result.

A portfolio project needs a question another person can test.

Fit the constant and the logistic model using the same allowed training information. Apply each frozen procedure to the same final 96 calls so each difference concerns a common population.

<a id="lesson-31-part-2"></a>

<p class="lesson-band"><strong>Chapter 31 / Steps 4–5 · Work it out · Assemble evidence that lets another learner repeat one complete project</strong></p>

<a id="lesson-31-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

<a id="lesson-31-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Take one saved request and identify its data version, training command, model version and returned result. Use this case to assemble evidence that lets another learner repeat one complete project.

**Worked reasoning.** Another learner can now locate the steps that produced the example.

**Work it through on paper.** Use the same held-out calls for the candidate and the training-only constant rule. Keep the split, inputs, metric and model version with the result so the difference can be checked.

**Manual calculation or check.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

<a id="lesson-31-part-3"></a>

<p class="lesson-band"><strong>Chapter 31 / Steps 6–7 · Model and app · What evidence would let another learner challenge your project result?</strong></p>

<a id="lesson-31-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the constant and the logistic model using the same allowed training information. Apply each frozen procedure to the same final 96 calls so each difference concerns a common population.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-31-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use the frozen call predictor and baseline to demonstrate what the evidence supports.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="lesson-31-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A portfolio project needs a question another person can test. Use the frozen call predictor and baseline to demonstrate what the evidence supports.

**Check your understanding.** What evidence would let another learner challenge your project result?

**Try it.** What would make a subscription-prediction portfolio project reproducible for a learner who has never seen it?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-31)

**You’re ready to continue when you can assemble evidence that lets another learner repeat one complete project** on the closing exercise and explain how you checked your answer.

**Next unit.** [31.1 · Beginner Projects](01-beginner-projects/README.md#beginner-projects). There you will build the smallest repeatable path from one call row to one displayed estimate.

<!-- learning-navigation: start 31 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 31 · 1 of 7 in this chapter**
> 📍 Course step 487 of 579 · Current chapter overview 31
>
> **[Next → 31.1 Beginner Projects](01-beginner-projects/README.md#beginner-projects)**
>
> [← Previous · 30.7 Additional Datasets by Domain](../30-practice-datasets/07-additional-datasets-by-domain/README.md#additional-datasets-by-domain)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 31 bottom -->
