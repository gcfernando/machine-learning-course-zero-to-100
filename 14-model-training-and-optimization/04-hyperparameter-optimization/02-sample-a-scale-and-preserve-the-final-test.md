<!-- node-id: 14.4.2; role: section -->
# Sample a scale and preserve the final test

**By the end of this unit, you can choose a search range appropriate to the scale of a parameter.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [14 Model Training and Optimization](../README.md#model-training-and-optimization) → [14.4 Hyperparameter Optimization](README.md#count-the-comparisons-in-a-search-budget) → 14.4.2 Practice

**Before you begin.** [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [2.3.2 · Gradient steps and learning rates](../../02-mathematical-foundations/03-optimization/02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [10.2.1 · Fit linear regression with a stable solver](../../10-supervised-learning/02-linear-models-for-regression/01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)

**Build on the parent lesson.** [14.4 · Hyperparameter Optimization](README.md#count-the-comparisons-in-a-search-budget) introduces how to calculate the fitting budget for a hyperparameter search.

**Before you start.** An update changes a model parameter. A loss quantifies prediction error. A gradient gives local directions of increase in that loss. [Revisit 2.3 · Optimization Foundations](../../02-mathematical-foundations/03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective).

<!-- unit-reading-map -->

**In this unit**

[1. Sample a scale and preserve the final test](#lesson-14-4-2-part-1) · [2. Work it out · Choose a search range appropriate to the scale of a parameter](#lesson-14-4-2-part-2) · [3. Model and app · Why should a random search leave the final cohort sealed?](#lesson-14-4-2-part-3) · [Practice and answers](#lesson-14-4-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 14.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 17 of 20 in this chapter**
> 📍 Course step 272 of 579 · Current lesson 14.4.2
>
> **[Next → 14.4.3 Audit an automated selection result](03-audit-an-automated-selection-result.md#audit-an-automated-selection-result)**
>
> [← Previous · 14.4.1 Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-4-2)

<!-- learning-navigation: end 14.4.2 top -->

</details>

<a id="lesson-14-4-2-part-1"></a>

<p class="lesson-band"><strong>Section 14.4.2 / Steps 1–3 · Sample a scale and preserve the final test</strong></p>

<a id="lesson-14-4-2-step-1"></a>

## 1. Introduction: build intuition

Steps from 0.001 to 0.01 to 0.1 each multiply the rate by ten. Why should a random search leave the final cohort sealed?

Sample settings inside the earliest cohort.

<a id="lesson-14-4-2-step-2"></a>

## 2. What it is and why it matters

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Regularization and learning rates often span orders of magnitude. A log-uniform draw gives equal probability mass to equal log intervals. Keep scaling inside folds and search only training/development data. GridSearchCV, RandomizedSearchCV and HalvingGridSearchCV are local interfaces. Optuna, Ray Tune, Hyperopt and KerasTuner organize richer trials. MLflow and Weights & Biases record configurations and artifacts but do not validate a split automatically.

**In the shared project.** A loss measures the cost of a prediction error. An objective combines losses into the quantity training seeks to reduce. A gradient describes the direction and rate of change of that quantity as parameters change.

<a id="lesson-14-4-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Tune settings on development data. A decrease in training loss alone is insufficient evidence of improvement on new calls.

Use a meaningful search scale and keep the final cohort outside both parameter sampling and stopping decisions.

<a id="lesson-14-4-2-part-2"></a>

<p class="lesson-band"><strong>Section 14.4.2 / Steps 4–5 · Work it out · Choose a search range appropriate to the scale of a parameter</strong></p>

<a id="lesson-14-4-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Sample a scale and preserve the final test. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.2.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

<a id="lesson-14-4-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Steps from 0.001 to 0.01 to 0.1 each multiply the rate by ten. Use this case to choose a search range appropriate to the scale of a parameter.

**Worked reasoning.** This explores different orders of magnitude without crowding the entire budget around large values.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 14.4.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>values</code> | <code>[0.0750389, 0.491633, 0.212352, 0.00473829]</code> |
| Terminal · final line | <code>[0.075039, 0.491633, 0.212352, 0.004738]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 14-model-training-and-optimization/04-hyperparameter-optimization/examples/14.4.2.py`. The [complete script](examples/14.4.2.py) also writes the displayed plot. Its calculation is

```python
import numpy as np
rng=np.random.default_rng(7)
values=np.exp(rng.uniform(np.log(.001),np.log(1),size=4)).tolist()
labels=['Trial '+str(i+1) for i in range(4)]
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.075039, 0.491633, 0.212352, 0.004738]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-14-4-2-part-3"></a>

<p class="lesson-band"><strong>Section 14.4.2 / Steps 6–7 · Model and app · Why should a random search leave the final cohort sealed?</strong></p>

<a id="lesson-14-4-2-step-6"></a>

## 6. Show how to apply the concept to a model

Sample settings inside the earliest cohort. A large search over final outcomes compromises the fixed test even when the code is automated.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-14-4-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A large search over final outcomes compromises the fixed test even when the code is automated.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-14-4-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Check every sampled rate lies between 0.001 and one. Change the seed and explain which repeatability claim changes. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.4.2.md) · [Fresh retry](practice/14.4.2.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-14-4-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Sample settings inside the earliest cohort. A large search over final outcomes compromises the fixed test even when the code is automated.

**Check your understanding.** Why should a random search leave the final cohort sealed?

**Try it.** Why might you sample learning rates across powers of ten rather than uniformly between zero and one?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-14-4-2)

**You’re ready to continue when you can choose a search range appropriate to the scale of a parameter** on the closing exercise and explain how you checked your answer.

**Next unit.** [14.4.3 · Automated Machine Learning (AutoML)](03-audit-an-automated-selection-result.md#audit-an-automated-selection-result). There you will record enough search information for a second person to reproduce the winner.

<!-- learning-navigation: start 14.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 17 of 20 in this chapter**
> 📍 Course step 272 of 579 · Current lesson 14.4.2
>
> **[Next → 14.4.3 Audit an automated selection result](03-audit-an-automated-selection-result.md#audit-an-automated-selection-result)**
>
> [← Previous · 14.4.1 Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-4-2)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.2.png)

<!-- learning-navigation: end 14.4.2 bottom -->
