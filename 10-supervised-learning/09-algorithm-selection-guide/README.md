<!-- node-id: 10.9; role: topic -->
# Choose from evidence and constraints

**By the end of this unit, you can choose between candidate models under accuracy and serving constraints.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → 10.9 Algorithm Selection Guide (Classical Supervised Learning)

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10 · Supervised Learning](../README.md#supervised-learning) introduces how to explain what a supervised model can predict when equal inputs have different observed answers.

**Before you start.** Supervised learning uses input rows with known answers. Regression predicts a number; classification predicts a category or its probability. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Choose from evidence and constraints](#lesson-10-9-part-1) · [2. Work it out · Choose between candidate models under accuracy and serving constraints](#lesson-10-9-part-2) · [3. Model and app · Which comparisons matter if two methods recommend exactly the same actions?](#lesson-10-9-part-3) · [Practice and answers](#lesson-10-9-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.9 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 23 of 23 in this chapter**
> 📍 Course step 206 of 579 · Current lesson 10.9
>
> **[Next → 11 Ensemble Learning](../../11-ensemble-learning/README.md#ensemble-learning)**
>
> [← Previous · 10.8.1 Declare the shape and cost of structured answers](../08-multi-class-and-multi-label-strategies/01-declare-the-shape-and-cost-of-structured-answers.md#declare-the-shape-and-cost-of-structured-answers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-9)

<!-- learning-navigation: end 10.9 top -->

</details>

<a id="lesson-10-9-part-1"></a>

<p class="lesson-band"><strong>Topic 10.9 / Steps 1–3 · Choose from evidence and constraints</strong></p>

<a id="lesson-10-9-step-1"></a>

## 1. Introduction: build intuition

Two candidates have similar error but one misses the response deadline. Which comparisons matter if two methods recommend exactly the same actions?

Use held-out probability error and the actual decision costs together.

<a id="lesson-10-9-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

Choose candidates from the objective, sample size, features, missingness, latency and interpretability requirements. A baseline can be retained when a complex model adds no development benefit. Linear models provide simple conditional effects, neighbors rely on distance, Naive Bayes relies on a likelihood factorization, kernels add flexible margins and trees represent threshold partitions. Forests and boosting combine trees and can improve tabular predictions, but their advantage depends on the task and tuning. K-means is a clustering method. Nearest-centroid classification is a separate supervised method.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-9-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Fit supervised models when reference answers are available. Without outcome labels you can explore patterns but cannot measure supervised prediction error.

Select a model under the actual predictive, latency and resource constraints rather than training fit alone.

<a id="lesson-10-9-part-2"></a>

<p class="lesson-band"><strong>Topic 10.9 / Steps 4–5 · Work it out · Choose between candidate models under accuracy and serving constraints</strong></p>

<a id="lesson-10-9-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.9.](../../assets/figures/10-supervised-learning/09-algorithm-selection-guide/figures/10.9.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

<a id="lesson-10-9-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two candidates have similar error but one misses the response deadline. Use this case to choose between candidate models under accuracy and serving constraints.

**Worked reasoning.** Check both against the declared acceptance conditions before choosing what to serve.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.9.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 8 · <code>x</code> | <code>[[0], [1], [2], [3], [4], [5], [6], [7]]</code> |
| Line 9 · <code>y</code> | <code>[3, 5, 7, 9, 11, 13, 15, 17]</code> |
| Line 17 · <code>query</code> | <code>[[3.5]]</code> |
| Terminal · final line | <code>fresh input 3.5 [8.0]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

The eight training rows and four development inputs are fixed before fitting. Every scaler or polynomial expansion belongs inside its Pipeline. The estimator and its parameters are declared before reading development errors. This exercise uses development rows for comparison and leaves the final test outside the script.

From the course folder run `python 10-supervised-learning/09-algorithm-selection-guide/examples/10.9.py`. The [complete file](examples/10.9.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error
x = np.arange(8, dtype=float).reshape(-1, 1)
y = 2 * x[:, 0] + 3
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = 2 * x_development[:, 0] + 3
model = DecisionTreeRegressor(max_depth=2, random_state=7)
model.fit(x, y)
prediction = model.predict(x_development)
print('development predictions', np.round(prediction, 4).tolist())
print('mean_absolute_error', round(mean_absolute_error(y_development, prediction), 4))
query = np.array([[3.5]])
print(f'fresh input {query[0, 0]:g}',  np.round(model.predict(query), 4).tolist())
```

Expected output

```text
development predictions [4.0, 8.0, 12.0, 16.0]
mean_absolute_error 0.0
fresh input 3.5 [8.0]
```

`fit` chooses values from training x and y. `predict` applies that saved choice. Square brackets select feature rows, `[:,0]` selects the first feature column, and `reshape(-1,1)` makes one feature per row. A development score summarizes the declared four rows and uses the named units. Four synthetic checks do not establish population accuracy. A missing import is resolved by installing [the chapter requirements](../requirements.txt) into the same interpreter.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-10-9-part-3"></a>

<p class="lesson-band"><strong>Topic 10.9 / Steps 6–7 · Model and app · Which comparisons matter if two methods recommend exactly the same actions?</strong></p>

<a id="lesson-10-9-step-6"></a>

## 6. Show how to apply the concept to a model

Use held-out probability error and the actual decision costs together. Equal contact decisions can hide different probability accuracy.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-9-step-7"></a>

## 7. Show the complete client-application-to-model flow

Equal contact decisions can hide different probability accuracy.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-10-9"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain which units the prediction uses and which rows selected its coefficients. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.9.md) · [Fresh retry](practice/10.9.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)

<a id="lesson-10-9-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use held-out probability error and the actual decision costs together. Equal contact decisions can hide different probability accuracy.

**Check your understanding.** Which comparisons matter if two methods recommend exactly the same actions?

**Try it.** Two candidate classifiers tie on development probability error but one exceeds the browser latency budget. What evidence should determine the choice?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-9)

**You’re ready to continue when you can choose between candidate models under accuracy and serving constraints** on the closing exercise and explain how you checked your answer.

**Next unit.** [11 · Ensemble Learning](../../11-ensemble-learning/README.md#ensemble-learning). There you will combine candidate predictions under a declared weighting rule.

<!-- learning-navigation: start 10.9 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 23 of 23 in this chapter**
> 📍 Course step 206 of 579 · Current lesson 10.9
>
> **[Next → 11 Ensemble Learning](../../11-ensemble-learning/README.md#ensemble-learning)**
>
> [← Previous · 10.8.1 Declare the shape and cost of structured answers](../08-multi-class-and-multi-label-strategies/01-declare-the-shape-and-cost-of-structured-answers.md#declare-the-shape-and-cost-of-structured-answers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-9)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/09-algorithm-selection-guide/figures/10.9.png)

<!-- learning-navigation: end 10.9 bottom -->
