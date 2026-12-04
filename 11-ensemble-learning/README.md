<!-- node-id: 11; role: chapter -->
# Ensemble Learning

**By the end of this unit, you can combine candidate predictions under a declared weighting rule.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 11.1 | Topic | [Ensemble Principles](01-ensemble-principles/README.md#ensemble-principles) |
| 11.2 | Topic | [Bagging](02-bagging/README.md#bagging) |
| 11.3 | Topic | [Boosting](03-boosting/README.md#boosting) |
| 11.4 | Topic | [Stacking and Blending](04-stacking-and-blending/README.md#stacking-and-blending) |
| 11.5 | Topic | [Practical Considerations](05-practical-considerations/README.md#practical-considerations) |

[Companion files, figures and worked solutions](../docs/companion-files/11.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** An ensemble combines several fitted rules. A base learner is one contributing rule. [Revisit 10.7 · Decision Trees](../10-supervised-learning/07-decision-trees/README.md#read-a-root-split-and-its-leaves).

<!-- unit-reading-map -->

**In this unit**

[1. Ensemble Learning](#lesson-11-part-1) · [2. Work it out · Combine candidate predictions under a declared weighting rule](#lesson-11-part-2) · [3. Model and app · What must be held fixed when comparing a fitted ensemble with a single rule?](#lesson-11-part-3) · [Practice and answers](#lesson-11-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 11 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 1 of 12 in this chapter**
> 📍 Course step 207 of 579 · Current chapter overview 11
>
> **[Next → 11.1 Ensemble Principles](01-ensemble-principles/README.md#ensemble-principles)**
>
> [← Previous · 10.9 Choose from evidence and constraints](../10-supervised-learning/09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 11 top -->

</details>

<a id="lesson-11-part-1"></a>

<p class="lesson-band"><strong>Chapter 11 / Steps 1–3 · Ensemble Learning</strong></p>

<a id="lesson-11-step-1"></a>

## 1. Introduction: build intuition

Two colleagues estimate the chance of subscription differently. A third averages their answers. When would that reduce an error?

Two candidate rules give illustrative probabilities of 0.2 and 0.6 for the same opportunity. What does an equal-weight average return?

<a id="lesson-11-step-2"></a>

## 2. What it is and why it matters

An ensemble combines multiple fitted rules. Averaging probabilities gives a combined estimate. Combining highly similar mistakes can leave much of the original error in place.

**Chapter guide and learning sequence**

> [!NOTE]
> Combine simple predictors and find out when they share an error. Start after the supervised baselines in Chapter 10. Run each worked file and change one input for the quiz.

- [11.1 Ensemble Principles](01-ensemble-principles/README.md)
- [11.2 Bagging](02-bagging/README.md)
- [11.2.1 Bootstrap Aggregating](02-bagging/01-bootstrap-aggregating.md)
- [11.2.2 Random Forest](02-bagging/02-random-forest.md)
- [11.3 Boosting](03-boosting/README.md)
- [11.3.1 AdaBoost](03-boosting/01-adaboost.md)
- [11.3.2 Gradient Boosting Machines (GBM)](03-boosting/02-gradient-boosting-machines-gbm.md)
- [11.3.3 Modern Gradient Boosting Libraries](03-boosting/03-modern-gradient-boosting-libraries.md)
- [11.4 Stacking and Blending](04-stacking-and-blending/README.md)
- [11.4.1 Build and Verify an Out-of-Fold Stack](04-stacking-and-blending/01-build-and-verify-an-out-of-fold-stack.md)
- [11.5 Practical Considerations](05-practical-considerations/README.md)

First calculations are available for every numbered section. The [fitting lab](forest-lab.py) fits a forest, boosting model and leakage-safe two-fold stack on the same training rows. Vendor-native benchmarking and independent review remain pending.

![Compare the three error bars from zero. Shorter bars indicate smaller average absolute errors on these 40 orders.](../assets/figures/11-ensemble-learning/figures/held-out-errors.png)

Compare the three error bars from zero. Shorter bars indicate smaller average absolute errors on these 40 orders. The plotted values come from [forest-lab.py](forest-lab.py).

## Sources and review

scikit-learn 1.6.1, ensemble documentation, read 2026-12-03. It covers bagging, forests, sequential corrections, stacking and their estimator APIs. [Ensemble methods](https://scikit-learn.org/1.6/modules/ensemble.html)

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

<a id="lesson-11-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use an ensemble when its members provide useful differences. Evaluate whether the improvement pays for the added computation.

Combine models when their errors differ and their outputs refer to the same target and time horizon.

Ask several predictors for an estimate on exactly the same customers.

Each training fold learns its own median, scaling, channel mapping and model. All nine candidates receive the same held-out customers. This checks generalization within the earliest cohort; the released classifier has a separate later evaluation.

<a id="lesson-11-part-2"></a>

<p class="lesson-band"><strong>Chapter 11 / Steps 4–5 · Work it out · Combine candidate predictions under a declared weighting rule</strong></p>

<a id="lesson-11-step-4"></a>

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

<a id="lesson-11-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two models return chances 0.2 and 0.6. Use this case to combine candidate predictions under a declared weighting rule.

**Worked reasoning.** With equal weights add them and divide by two to get 0.4. Check that they predict the same event.

**Work it through on paper.** Add 0.2 and 0.6, then divide by two to obtain 0.4. Averaging arithmetic is easy to check. Whether it helps requires later outcomes for the same opportunities scored by both rules.

**Manual calculation or check.** Partition the first 48 customers into three held-out groups of 16. In each round fit on 32 customers (64 calls), score the other 32 calls, and pool the 96 held-out predictions. Smaller mean squared probability error is better.

From the course folder run `python projects/pre-call/course_cases.py candidates`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (candidates)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    trial = run(["candidates"])["candidates"]
    print(trial["customers"], trial["folds"], trial["held_out_predictions_each"])
    for name, error in sorted(trial["brier"].items(), key=lambda item: item[1]):
        print(name, error)

<a id="lesson-11-part-3"></a>

<p class="lesson-band"><strong>Chapter 11 / Steps 6–7 · Model and app · What must be held fixed when comparing a fitted ensemble with a single rule?</strong></p>

<a id="lesson-11-step-6"></a>

## 6. Show how to apply the concept to a model

Each training fold learns its own median, scaling, channel mapping and model. All nine candidates receive the same held-out customers. This checks generalization within the earliest cohort; the released classifier has a separate later evaluation.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-11-step-7"></a>

## 7. Show the complete client-application-to-model flow

Averaging helps only if the combined mistakes become smaller.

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

<a id="lesson-11-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Ask several predictors for an estimate on exactly the same customers. Averaging helps only if the combined mistakes become smaller.

**Check your understanding.** What must be held fixed when comparing a fitted ensemble with a single rule?

**Try it.** Two candidate models give illustrative subscription probabilities of 0.3 and 0.7. What would equal-weight averaging display before rounding?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-11)

**You’re ready to continue when you can combine candidate predictions under a declared weighting rule** on the closing exercise and explain how you checked your answer.

**Next unit.** [11.1 · Ensemble Principles](01-ensemble-principles/README.md#ensemble-principles). There you will combine votes and state what a majority hides.

<!-- learning-navigation: start 11 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 1 of 12 in this chapter**
> 📍 Course step 207 of 579 · Current chapter overview 11
>
> **[Next → 11.1 Ensemble Principles](01-ensemble-principles/README.md#ensemble-principles)**
>
> [← Previous · 10.9 Choose from evidence and constraints](../10-supervised-learning/09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 11 bottom -->
