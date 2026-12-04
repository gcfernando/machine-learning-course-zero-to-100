<!-- node-id: 14.4; role: topic -->
# Count the comparisons in a search budget

**By the end of this unit, you can calculate the fitting budget for a hyperparameter search.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [14 Model Training and Optimization](../README.md#model-training-and-optimization) → 14.4 Hyperparameter Optimization

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 14.4.1 | Section | [Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric) |
| 14.4.2 | Section | [Sample a scale and preserve the final test](02-sample-a-scale-and-preserve-the-final-test.md#sample-a-scale-and-preserve-the-final-test) |
| 14.4.3 | Section | [Audit an automated selection result](03-audit-an-automated-selection-result.md#audit-an-automated-selection-result) |

**Before you begin.** [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [2.3.2 · Gradient steps and learning rates](../../02-mathematical-foundations/03-optimization/02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [10.2.1 · Fit linear regression with a stable solver](../../10-supervised-learning/02-linear-models-for-regression/01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)

**Build on the parent lesson.** [14 · Model Training and Optimization](../README.md#model-training-and-optimization) introduces how to predict how moving a probability toward its observed answer changes training loss.

**Before you start.** An update changes a model parameter. A loss quantifies prediction error. A gradient gives local directions of increase in that loss. [Revisit 2.3 · Optimization Foundations](../../02-mathematical-foundations/03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective).

<!-- unit-reading-map -->

**In this unit**

[1. Count the comparisons in a search budget](#lesson-14-4-part-1) · [2. Work it out · Calculate the fitting budget for a hyperparameter search](#lesson-14-4-part-2) · [3. Model and app · How many fits do nine candidates and three folds require?](#lesson-14-4-part-3) · [Practice and answers](#lesson-14-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 14.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 15 of 20 in this chapter**
> 📍 Course step 270 of 579 · Current lesson 14.4
>
> **[Next → 14.4.1 Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric)**
>
> [← Previous · 14.3.3 Constrain a tree before comparing errors](../03-regularization-techniques/03-constrain-a-tree-before-comparing-errors.md#constrain-a-tree-before-comparing-errors)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-4)

<!-- learning-navigation: end 14.4 top -->

</details>

<a id="lesson-14-4-part-1"></a>

<p class="lesson-band"><strong>Topic 14.4 / Steps 1–3 · Count the comparisons in a search budget</strong></p>

<a id="lesson-14-4-step-1"></a>

## 1. Introduction: build intuition

Two learning rates paired with three penalties make six candidates. How many fits do nine candidates and three folds require?

Nine candidates each receive the same three customer-group folds.

<a id="lesson-14-4-step-2"></a>

## 2. What it is and why it matters

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Hyperparameters control model structure or training choices. A grid tries declared combinations; random search samples from declared distributions. Bayesian search uses prior evaluations to propose candidates. Successive halving, Hyperband and ASHA allocate budget progressively, while population-based and evolutionary methods mutate or replace candidates. All choices need fitting, evaluation and logging boundaries.

**In the shared project.** A loss measures the cost of a prediction error. An objective combines losses into the quantity training seeks to reduce. A gradient describes the direction and rate of change of that quantity as parameters change.

<a id="lesson-14-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Tune settings on development data. A decrease in training loss alone is insufficient evidence of improvement on new calls.

Count folds and repeated fits when budgeting hyperparameter search.

<a id="lesson-14-4-part-2"></a>

<p class="lesson-band"><strong>Topic 14.4 / Steps 4–5 · Work it out · Calculate the fitting budget for a hyperparameter search</strong></p>

<a id="lesson-14-4-step-4"></a>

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

![Count the comparisons in a search budget. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

<a id="lesson-14-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two learning rates paired with three penalties make six candidates. Use this case to calculate the fitting budget for a hyperparameter search.

**Worked reasoning.** Testing each on four folds takes 24 fits before any final refit.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 14.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>values</code> | <code>[3, 6, 12]</code> |
| Terminal · final line | <code>[3.0, 6.0, 12.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 14-model-training-and-optimization/04-hyperparameter-optimization/examples/14.4.py`. The [complete script](examples/14.4.py) also writes the displayed plot. Its calculation is

```python
values=[3,6,12]
labels=['Three one-dimensional settings','Two by three grid','Two by three by two grid']
print([round(float(v),6) for v in values])
```

Expected output

```text
[3.0, 6.0, 12.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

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

<a id="lesson-14-4-part-3"></a>

<p class="lesson-band"><strong>Topic 14.4 / Steps 6–7 · Model and app · How many fits do nine candidates and three folds require?</strong></p>

<a id="lesson-14-4-step-6"></a>

## 6. Show how to apply the concept to a model

Nine candidates times three held-out folds require 27 fits, each including its own learned preprocessing.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-14-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Count the resulting 27 fits before budgeting another search.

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

<a id="quiz-14-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A grid has three alpha choices, two depths and two seeds. How many fits before folds? Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.4.md) · [Fresh retry](practice/14.4.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [14.4.1 Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md)
- [14.4.2 Sample a scale and preserve the final test](02-sample-a-scale-and-preserve-the-final-test.md)
- [14.4.3 Audit an automated selection result](03-audit-an-automated-selection-result.md)

> [!TIP]
> [Work through Bayesian search, successive halving, Hyperband, population-based training and a tiny architecture search](../../docs/advanced-depth-workshop.md#search-spaces).

<a id="lesson-14-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Nine candidates each receive the same three customer-group folds. Count the resulting 27 fits before budgeting another search.

**Check your understanding.** How many fits do nine candidates and three folds require?

**Try it.** Three learning rates and four penalty values are evaluated across three folds. How many candidate fits does that require?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-14-4)

**You’re ready to continue when you can calculate the fitting budget for a hyperparameter search** on the closing exercise and explain how you checked your answer.

**Next unit.** [14.4.1 · Search Strategies](01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric). There you will choose among candidate settings using the declared score direction.

<!-- learning-navigation: start 14.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 15 of 20 in this chapter**
> 📍 Course step 270 of 579 · Current lesson 14.4
>
> **[Next → 14.4.1 Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric)**
>
> [← Previous · 14.3.3 Constrain a tree before comparing errors](../03-regularization-techniques/03-constrain-a-tree-before-comparing-errors.md#constrain-a-tree-before-comparing-errors)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-4)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.png)

<!-- learning-navigation: end 14.4 bottom -->
