<!-- node-id: 15; role: chapter -->
# Model Evaluation, Selection, and Comparison

**By the end of this unit, you can choose a measure that evaluates the part of a prediction system you care about.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 15.1 | Topic | [Classification Metrics](01-classification-metrics/README.md#classification-metrics) |
| 15.2 | Topic | [Regression Metrics](02-regression-metrics/README.md#regression-metrics) |
| 15.3 | Topic | [Metrics for Other Tasks](03-metrics-for-other-tasks/README.md#metrics-for-other-tasks) |
| 15.4 | Topic | [Visualization for Model Evaluation](04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation) |
| 15.5 | Topic | [Error Analysis](05-error-analysis/README.md#error-analysis) |
| 15.6 | Topic | [Model Selection and Comparison](06-model-selection-and-comparison/README.md#model-selection-and-comparison) |
| 15.7 | Topic | [Robustness and Reliability Testing](07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing) |
| 15.8 | Topic | [Offline vs. Online Evaluation](08-offline-vs-online-evaluation/README.md#offline-vs-online-evaluation) |

[Companion files, figures and worked solutions](../docs/companion-files/15.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Model Evaluation, Selection, and Comparison](#lesson-15-part-1) · [2. Work it out · Choose a measure that evaluates the part of a prediction system you care about](#lesson-15-part-2) · [3. Model and app · Can two policies agree on every action and have different probability accuracy?](#lesson-15-part-3) · [Practice and answers](#lesson-15-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 1 of 22 in this chapter**
> 📍 Course step 276 of 579 · Current chapter overview 15
>
> **[Next → 15.1 Classification Metrics](01-classification-metrics/README.md#classification-metrics)**
>
> [← Previous · 14.5.1 Check a gradient and its update before tuning](../14-model-training-and-optimization/05-training-workflow-and-diagnostics/01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 15 top -->

</details>

<a id="lesson-15-part-1"></a>

<p class="lesson-band"><strong>Chapter 15 / Steps 1–3 · Model Evaluation, Selection, and Comparison</strong></p>

<a id="lesson-15-step-1"></a>

## 1. Introduction: build intuition

Two predictors tell the browser to contact everyone. One could still be much worse at estimating probabilities.

Two rules both say contact, but one gives 0.2 and the other 0.8. Can one action tell them apart?

<a id="lesson-15-step-2"></a>

## 2. What it is and why it matters

A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

**Chapter guide and learning sequence**

> [!NOTE]
> Use outcomes, predictions and actions as separate columns. In every calculation name the positive class, denominator and unit. Start after Chapter 09 on splits and Chapter 10 on baselines.

- [15.1 Classification Metrics](01-classification-metrics/README.md)
- [15.1.1 Confusion-Matrix-Based Metrics](01-classification-metrics/01-confusion-matrix-based-metrics.md)
- [15.1.2 Threshold-Independent Metrics](01-classification-metrics/02-threshold-independent-metrics.md)
- [15.1.3 Probability Calibration](01-classification-metrics/03-probability-calibration.md)
- [15.1.4 Decision Thresholds](01-classification-metrics/04-decision-thresholds.md)
- [15.1.5 Measure Calibration and Choose a Decision](01-classification-metrics/05-measure-calibration-and-choose-a-decision.md)
- [15.1.6 Evaluate a Policy That Sends Some Cases to People](01-classification-metrics/06-evaluate-a-policy-that-sends-some-cases-to-people.md)
- [15.2 Regression Metrics](02-regression-metrics/README.md)
- [15.2.1 Check Regression Metric Edge Cases](02-regression-metrics/01-check-regression-metric-edge-cases.md)
- [15.3 Metrics for Other Tasks](03-metrics-for-other-tasks/README.md)
- [15.3.1 Measure Mistakes on Ordered Ratings](03-metrics-for-other-tasks/01-measure-mistakes-on-ordered-ratings.md)
- [15.4 Visualization for Model Evaluation](04-visualization-for-model-evaluation/README.md)
- [15.5 Error Analysis](05-error-analysis/README.md)
- [15.6 Model Selection and Comparison](06-model-selection-and-comparison/README.md)
- [15.6.1 Selection Principles](06-model-selection-and-comparison/01-selection-principles.md)
- [15.6.2 Statistical Comparison](06-model-selection-and-comparison/02-statistical-comparison.md)
- [15.6.3 Information Criteria (Statistical Models)](06-model-selection-and-comparison/03-information-criteria-statistical-models.md)
- [15.6.4 Compare Paired Results and Practical Effects](06-model-selection-and-comparison/04-compare-paired-results-and-practical-effects.md)
- [15.7 Robustness and Reliability Testing](07-robustness-and-reliability-testing/README.md)
- [15.8 Offline vs. Online Evaluation](08-offline-vs-online-evaluation/README.md)
- [15.8.1 Check Which Outcomes You Can Observe](08-offline-vs-online-evaluation/01-check-which-outcomes-you-can-observe.md)

[Run the complete metric audit](../projects/pre-call/audit.py) and [read the decision report](../projects/pre-call/model.md). The project covers AP vs trapezoidal PR area, nonfinite R squared, review capacity, weighting and selectively observed outcomes. Further distributional, slice-uncertainty and deployment trials remain pending.

## Sources and review

scikit-learn 1.6.1, [model evaluation](https://scikit-learn.org/1.6/modules/model_evaluation.html), read 2026-12-03. Supports definitions and edge conventions. The lab records exact runtime behavior.

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

> [!TIP]
> [Work through binary, probability and regression metric contracts](metric-contract-lab.md).

<a id="lesson-15-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Evaluate probability quality and downstream actions separately when both appear in the client.

Compare probability accuracy and contact decisions separately.

Fit the constant and the logistic model using the same allowed training information. Apply each frozen procedure to the same final 96 calls so each difference concerns a common population.

<a id="lesson-15-part-2"></a>

<p class="lesson-band"><strong>Chapter 15 / Steps 4–5 · Work it out · Choose a measure that evaluates the part of a prediction system you care about</strong></p>

<a id="lesson-15-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

<a id="lesson-15-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two models can recommend contact for everyone while assigning different chances. Use this case to choose a measure that evaluates the part of a prediction system you care about.

**Worked reasoning.** Identical actions then give identical action counts, even when the probabilities differ in quality.

**Work it through on paper.** For an illustrative observed subscription, their squared probability errors are 0.64 and 0.04. A decision count can hide this difference. Keep the probability measure and the action measure separate.

**Manual calculation or check.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

<a id="lesson-15-part-3"></a>

<p class="lesson-band"><strong>Chapter 15 / Steps 6–7 · Model and app · Can two policies agree on every action and have different probability accuracy?</strong></p>

<a id="lesson-15-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the constant and the logistic model using the same allowed training information. Apply each frozen procedure to the same final 96 calls so each difference concerns a common population.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-step-7"></a>

## 7. Show the complete client-application-to-model flow

They answer different questions even on exactly the same 96 calls.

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

<a id="lesson-15-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare probability accuracy and contact decisions separately. They answer different questions even on exactly the same 96 calls.

**Check your understanding.** Can two policies agree on every action and have different probability accuracy?

**Try it.** All 96 final calls receive a contact recommendation. Can accuracy of the actions alone tell you whether the probabilities are calibrated?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-15)

**You’re ready to continue when you can choose a measure that evaluates the part of a prediction system you care about** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.1 · Classification Metrics](01-classification-metrics/README.md#classification-metrics). There you will derive true and false decisions by crossing actions with observed outcomes.

<!-- learning-navigation: start 15 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 1 of 22 in this chapter**
> 📍 Course step 276 of 579 · Current chapter overview 15
>
> **[Next → 15.1 Classification Metrics](01-classification-metrics/README.md#classification-metrics)**
>
> [← Previous · 14.5.1 Check a gradient and its update before tuning](../14-model-training-and-optimization/05-training-workflow-and-diagnostics/01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 15 bottom -->
