<!-- node-id: 10; role: chapter -->
# Supervised learning

**By the end of this unit, you can explain what a supervised model can predict when equal inputs have different observed answers.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 10.1 | Topic | [Regression baseline](01-baselines/README.md#regression-baseline) |
| 10.2 | Topic | [A fitted line on measured inputs](02-linear-models-for-regression/README.md#a-fitted-line-on-measured-inputs) |
| 10.3 | Topic | [Predict an event before choosing an action](03-linear-models-for-classification/README.md#predict-an-event-before-choosing-an-action) |
| 10.4 | Topic | [Use stored examples as the prediction rule](04-instance-based-learning/README.md#use-stored-examples-as-the-prediction-rule) |
| 10.5 | Topic | [Use a probability model for the observed features](05-probabilistic-models/README.md#use-a-probability-model-for-the-observed-features) |
| 10.6 | Topic | [Fit a margin on a scaled feature](06-support-vector-machines-svm/README.md#fit-a-margin-on-a-scaled-feature) |
| 10.7 | Topic | [Read a root split and its leaves](07-decision-trees/README.md#read-a-root-split-and-its-leaves) |
| 10.8 | Topic | [Choose whether labels can occur together](08-multi-class-and-multi-label-strategies/README.md#choose-whether-labels-can-occur-together) |
| 10.9 | Topic | [Choose from evidence and constraints](09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints) |

[Companion files, figures and worked solutions](../docs/companion-files/10.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** Supervised learning uses input rows with known answers. Regression predicts a number; classification predicts a category or its probability. [Revisit 4.3 · Supervised Task Types](../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Supervised learning](#lesson-10-part-1) · [2. Work it out · Explain what a supervised model can predict when equal inputs have different observed answers](#lesson-10-part-2) · [3. Model and app · How would you decide which call prediction rule to trust for a new customer?](#lesson-10-part-3) · [Practice and answers](#lesson-10-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 1 of 23 in this chapter**
> 📍 Course step 184 of 579 · Current chapter overview 10
>
> **[Next → 10.1 Regression baseline](01-baselines/README.md#regression-baseline)**
>
> [← Previous · 9.5 Evaluate the distribution you intend to serve](../09-data-splitting-validation-strategy-and-data-leakage/05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 10 top -->

</details>

<a id="lesson-10-part-1"></a>

<p class="lesson-band"><strong>Chapter 10 / Steps 1–3 · Supervised learning</strong></p>

<a id="lesson-10-step-1"></a>

## 1. Introduction: build intuition

Before a call, you can learn from earlier callers whose outcomes are known. What form should the rule's answer take?

Two email opportunities both have one prior contact, but only one ends in subscription. What can supervised learning extract?

<a id="lesson-10-step-2"></a>

## 2. What it is and why it matters

Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

**Chapter guide and learning sequence**

> [!NOTE]
> How can a rule learned from labeled examples make a useful new prediction? A regression returns a numerical response with units. A classifier returns a class or a score associated with classes. Read Chapters 1–3 and 9 first, including arrays, error summaries, fitted preprocessing and evaluation boundaries. Estimated study time is two to four sessions, with additional practice for count and structured-output specializations.

## Freeze the demonstration before looking at errors

Each lesson declares eight synthetic training rows with one feature. The ordinary regression response is two times input plus three, measured in count units. The currency lesson declares prices in SEK from expm1 of a linear score. The classification label is one for input at least four and zero otherwise. Four interleaved development input values provide a checked comparison. These fixed generated relations are software and reasoning examples, not evidence about real orders.

The code declares the estimator family and hyperparameters before fitting. Every scaler and feature expansion is inside the fitted pipeline. The supporting regularization comparison selects alpha using cross-validation within the training rows, then evaluates the selected fit on the same development rows as its competitors. The final test is reserved outside these examples. An adjustment prompted by a checked outcome requires a fresh final evaluation for claims about the changed design.

## Topic route

1. [Baselines](01-baselines/README.md)
2. [Regression](02-linear-models-for-regression/README.md)
3. [Linear classification](03-linear-models-for-classification/README.md)
4. [Instance-based learning](04-instance-based-learning/README.md)
5. [Probabilistic models](05-probabilistic-models/README.md)
6. [Support vector machines](06-support-vector-machines-svm/README.md)
7. [Decision trees](07-decision-trees/README.md)
8. [Multiple and structured classes](08-multi-class-and-multi-label-strategies/README.md)
9. [Selection under project constraints](09-algorithm-selection-guide/README.md)

## Compare the assumptions on one permitted development set

Install the [chapter requirements](requirements.txt) into the same interpreter used to run the lessons. Run `python 10-supervised-learning/advanced_checks.py` from the course root. It verifies a least-squares solution against a gradient calculation, reports coefficient intervals on a separate noisy training response, and compares regularization, robust regressors, count models, original/log-price fits and classifiers on fixed development inputs. [Recorded outputs](advanced-run.json) contain the observed values.

For count data with excess zeros, use the [four specialization experiments](../projects/data-audit/README.md#four-specialization-checks). The count experiment reports the probability of a positive event, its positive mean, zero-share predictions, positive-size errors and all-count errors on the same held-out counts. Its finite empirical positive distribution makes a bounded CPU hurdle model. The ordered-rating example distinguishes a class error from its distance and declared cost.

A noisy OLS confidence interval depends on its linear-error assumptions. A Poisson or negative-binomial mean model also needs distributional checks. The fixed-alpha negative-binomial example uses alpha one as a declared candidate; it does not estimate dispersion from these few records. A successful fit alone does not validate those assumptions.

## Chapter checkpoint

Choose a task with a clear prediction cutoff. State the target, units, fitting partition, candidate family and baseline before fitting. Learn preparation in each training fold. Compare candidates on identical permitted development rows using an error with the intended units. Explain one likely failure and one benefit that matters to the user. Freeze the final candidate and action policy before opening the final test.

[Sources](sources.md) · [Verification and remaining scope](review.md) · [Course home](../README.md)

<a id="lesson-10-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Fit supervised models when reference answers are available. Without outcome labels you can explore patterns but cannot measure supervised prediction error.

Use supervised learning when inputs and independently observed targets can be paired. Test the rule on later examples.

A decision is due before the call.

Each training fold learns its own median, scaling, channel mapping and model. All nine candidates receive the same held-out customers. This checks generalization within the earliest cohort; the released classifier has a separate later evaluation.

<a id="lesson-10-part-2"></a>

<p class="lesson-band"><strong>Chapter 10 / Steps 4–5 · Work it out · Explain what a supervised model can predict when equal inputs have different observed answers</strong></p>

<a id="lesson-10-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Both outcomes occur for the same two email features. A candidate that memorizes people can look stronger if their calls leak across folds.

![Each point gives one candidate’s held-out probability error](../assets/figures/pre-call/candidate-errors.png)

*Each point gives one candidate’s held-out probability error.*

<a id="lesson-10-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two callers have identical visible details and opposite outcomes. Use this case to explain what a supervised model can predict when equal inputs have different observed answers.

**Worked reasoning.** A deterministic scorer sees the same inputs twice. It can estimate a chance while lacking evidence to distinguish the individuals.

**Work it through on paper.** The two records supply the same inputs and two observed outcomes. A deterministic rule using those inputs must give both the same prediction. Test how well its probabilities work across many later opportunities.

**Manual calculation or check.** Partition the first 48 customers into three held-out groups of 16. In each round fit on 32 customers (64 calls), score the other 32 calls, and pool the 96 held-out predictions. Smaller mean squared probability error is better.

From the course folder run `python projects/pre-call/course_cases.py candidates`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (candidates)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    trial = run(["candidates"])["candidates"]
    print(trial["customers"], trial["folds"], trial["held_out_predictions_each"])
    for name, error in sorted(trial["brier"].items(), key=lambda item: item[1]):
        print(name, error)

<a id="lesson-10-part-3"></a>

<p class="lesson-band"><strong>Chapter 10 / Steps 6–7 · Model and app · How would you decide which call prediction rule to trust for a new customer?</strong></p>

<a id="lesson-10-step-6"></a>

## 6. Show how to apply the concept to a model

Each training fold learns its own median, scaling, channel mapping and model. All nine candidates receive the same held-out customers. This checks generalization within the earliest cohort; the released classifier has a separate later evaluation.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-step-7"></a>

## 7. Show the complete client-application-to-model flow

Compare rules on customers the rules have never seen.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-10-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A decision is due before the call. Compare rules on customers the rules have never seen.

**Check your understanding.** How would you decide which call prediction rule to trust for a new customer?

**Try it.** Two email calls with one prior contact have opposite labels. What can supervised learning still estimate from inputs like these?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-10)

**You’re ready to continue when you can explain what a supervised model can predict when equal inputs have different observed answers** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.1 · Baselines](01-baselines/README.md#regression-baseline). There you will compute a constant regression baseline and use it as a comparison.

<!-- learning-navigation: start 10 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 1 of 23 in this chapter**
> 📍 Course step 184 of 579 · Current chapter overview 10
>
> **[Next → 10.1 Regression baseline](01-baselines/README.md#regression-baseline)**
>
> [← Previous · 9.5 Evaluate the distribution you intend to serve](../09-data-splitting-validation-strategy-and-data-leakage/05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 10 bottom -->
