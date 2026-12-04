<!-- node-id: 4; role: chapter -->
# Machine learning fundamentals

**By the end of this unit, you can compare a learned prediction rule against a simple baseline on fresh calls.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 4.1 | Topic | [Decide whether examples should choose the rule](01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule) |
| 4.2 | Topic | [Match the learning setting to the available feedback](02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback) |
| 4.3 | Topic | [Choose what form the prediction must take](03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take) |
| 4.4 | Topic | [Separate choosing a model from checking it](04-core-concepts/README.md#separate-choosing-a-model-from-checking-it) |
| 4.5 | Topic | [Put the evaluation boundary into the workflow](05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) |

[Companion files, figures and worked solutions](../docs/companion-files/04.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Machine learning fundamentals](#lesson-4-part-1) · [2. Work it out · Compare a learned prediction rule against a simple baseline on fresh calls](#lesson-4-part-2) · [3. Model and app · Does fitting coefficients guarantee a better probability estimate?](#lesson-4-part-3) · [Practice and answers](#lesson-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 1 of 12 in this chapter**
> 📍 Course step 65 of 579 · Current chapter overview 4
>
> **[Next → 4.1 Decide whether examples should choose the rule](01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule)**
>
> [← Previous · 3.5.1 Check identification before fitting](../03-probability-and-statistics/05-causal-inference-optional-advanced/01-identification-estimation-and-sensitivity.md#check-identification-before-fitting)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 4 top -->

</details>

<a id="lesson-4-part-1"></a>

<p class="lesson-band"><strong>Chapter 4 / Steps 1–3 · Machine learning fundamentals</strong></p>

<a id="lesson-4-step-1"></a>

## 1. Introduction: build intuition

Imagine two people estimating a customer's chance of subscribing. One writes down a rule in advance. The other chooses its numbers from earlier calls.

How would a rule that ignores all customer features score the next email opportunity?

<a id="lesson-4-step-2"></a>

## 2. What it is and why it matters

A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

**Chapter guide and learning sequence**

> [!NOTE]
> Can a rule learned from examples help a real decision? By the end of this chapter you will name the input and target, distinguish learning settings and output contracts, compare fitting and new-case performance, and explain when a simple rule is adequate.

Start after the first prediction exercise, basic counting and Chapter 1 Python lists and loops. Review prerequisites at each topic if a symbol is new. The chapter begins with concrete decisions. Advanced bridges explain the scope of learning-theory terms before later mathematical treatment. The examples are small, original synthetic fixtures and run offline with Python's standard library.

- [4.1 — Decide whether examples should choose the rule](01-what-is-machine-learning/README.md)
- [4.2 — Match the learning setting to the available feedback](02-learning-paradigms/README.md)
- [4.3 — Choose what form the prediction must take](03-supervised-task-types/README.md)
- [4.4 — Separate choosing a model from checking it](04-core-concepts/README.md)
- [4.5 — Put the evaluation boundary into the workflow](05-lifecycle/README.md)

## Chapter checkpoint

Write a short brief for predicting packing duration. State one input known at submission, the target with its unit, the observation unit, the time the outcome becomes available and a simple baseline. Explain which data may choose a model and which must be reserved to check it. Then convert the task into a late/on-time alert under a declared review capacity. Explain why the output type and loss change.

An acceptable duration brief uses submitted item count as a feature, one order as its unit, actual packing minutes as its target and a training-only constant or simple count rule as its baseline. The outcome becomes known when packing finishes. A later delivery outcome has a different horizon. Fit and tune on permitted development partitions, freeze the whole workflow before final testing, and select an alert using probabilities, costs and capacity. If this distinction is difficult, revisit 4.3, 4.4.1, 4.4.5 and 4.5.1 and complete a fresh retry.

[Continue to problem framing](../05-problem-framing-and-data-collection/README.md) · [Course home](../README.md) · [All chapters](../docs/chapters.md) · [Sources](sources.md) · [Author verification](evidence/review.md)

<a id="lesson-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Use machine learning for a recurring prediction with suitable historical examples. A fixed contract is preferable for enforcing a known input rule.

A learned rule needs a repeatable comparison against a simple alternative on later customers.

Fit the constant and the logistic model using the same allowed training information. Apply each frozen procedure to the same final 96 calls so each difference concerns a common population.

<a id="lesson-4-part-2"></a>

<p class="lesson-band"><strong>Chapter 4 / Steps 4–5 · Work it out · Compare a learned prediction rule against a simple baseline on fresh calls</strong></p>

<a id="lesson-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

<a id="lesson-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Would a complicated rule help if it performed exactly like a constant guess?

**Worked reasoning.** Score both on the same unused calls and count mistakes in the same way.

**Work it through on paper.** The training group contains 28 positive outcomes among 96 calls. Its constant estimate is 28/96, about 0.292, for every later request. That gives a feature-based model a comparison it must earn.

**Manual calculation or check.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

<a id="lesson-4-part-3"></a>

<p class="lesson-band"><strong>Chapter 4 / Steps 6–7 · Model and app · Does fitting coefficients guarantee a better probability estimate?</strong></p>

<a id="lesson-4-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the constant and the logistic model using the same allowed training information. Apply each frozen procedure to the same final 96 calls so each difference concerns a common population.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

A learned rule needs a repeatable comparison against a simple alternative on later customers.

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

<a id="lesson-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A learned rule needs a repeatable comparison against a simple alternative on later customers.

**Check your understanding.** Does fitting coefficients guarantee a better probability estimate?

**Try it.** How would you tell whether learning from the calls helps more than returning the training subscription rate every time?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-4)

**You’re ready to continue when you can compare a learned prediction rule against a simple baseline on fresh calls** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.1 · What Is Machine Learning?](01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule). There you will decide which parts of an application need a learned rule.

<!-- learning-navigation: start 4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 1 of 12 in this chapter**
> 📍 Course step 65 of 579 · Current chapter overview 4
>
> **[Next → 4.1 Decide whether examples should choose the rule](01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule)**
>
> [← Previous · 3.5.1 Check identification before fitting](../03-probability-and-statistics/05-causal-inference-optional-advanced/01-identification-estimation-and-sensitivity.md#check-identification-before-fitting)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 4 bottom -->
