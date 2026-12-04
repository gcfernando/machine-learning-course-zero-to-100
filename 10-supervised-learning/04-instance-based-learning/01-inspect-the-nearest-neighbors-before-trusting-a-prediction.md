<!-- node-id: 10.4.1; role: section -->
# Inspect the nearest neighbors before trusting a prediction

**By the end of this unit, you can inspect neighboring observations and their outcomes before trusting a prediction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → [10.4 Instance-Based Learning](README.md#use-stored-examples-as-the-prediction-rule) → 10.4.1 K-Nearest Neighbors (KNN)

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10.4 · Instance-Based Learning](README.md#use-stored-examples-as-the-prediction-rule) introduces how to calculate a neighbor-based prediction from stored examples.

**Before you start.** Supervised learning uses input rows with known answers. Regression predicts a number; classification predicts a category or its probability. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect the nearest neighbors before trusting a prediction](#lesson-10-4-1-part-1) · [2. Work it out · Inspect neighboring observations and their outcomes before trusting a prediction](#lesson-10-4-1-part-2) · [3. Model and app · Can the closest training call have exactly the same inputs and a different label?](#lesson-10-4-1-part-3) · [Practice and answers](#lesson-10-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 15 of 23 in this chapter**
> 📍 Course step 198 of 579 · Current lesson 10.4.1
>
> **[Next → 10.5 Use a probability model for the observed features](../05-probabilistic-models/README.md#use-a-probability-model-for-the-observed-features)**
>
> [← Previous · 10.4 Use stored examples as the prediction rule](README.md#use-stored-examples-as-the-prediction-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-4-1)

<!-- learning-navigation: end 10.4.1 top -->

</details>

<a id="lesson-10-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 10.4.1 / Steps 1–3 · Inspect the nearest neighbors before trusting a prediction</strong></p>

<a id="lesson-10-4-1-step-1"></a>

## 1. Introduction: build intuition

Two equally near calls have opposite answers. Can the closest training call have exactly the same inputs and a different label?

Both email rows carry identical inputs and different outcomes.

<a id="lesson-10-4-1-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

For a query near the class boundary, choosing one versus three neighbors can change the vote. Euclidean distance squares coordinate differences, Manhattan adds their absolute values and Minkowski generalizes those norms. Cosine compares direction under a specified normalization. Distance-weighted votes emphasize closer examples. Tune k within training folds. KD-trees and ball trees organize exact searches; high dimensionality can erode their advantage. Approximate retrieval exchanges exactness for speed and needs its own recall check.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Fit supervised models when reference answers are available. Without outcome labels you can explore patterns but cannot measure supervised prediction error.

Inspect nearby examples when distances tie, inputs are unfamiliar or labels disagree.

<a id="lesson-10-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 10.4.1 / Steps 4–5 · Work it out · Inspect neighboring observations and their outcomes before trusting a prediction</strong></p>

<a id="lesson-10-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

**Miniature example.**

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.4.1.](../../assets/figures/10-supervised-learning/04-instance-based-learning/figures/10.4.1.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

<a id="lesson-10-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two equally near calls have opposite answers. Use this case to inspect neighboring observations and their outcomes before trusting a prediction.

**Worked reasoning.** Inspect their labels, distances and the tie or averaging rule. Equal proximity alone cannot identify a certain outcome.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 10 · <code>x</code> | <code>[[0], [1], [2], [3], [4], [5], [6], [7]]</code> |
| Line 11 · <code>y</code> | <code>[0, 0, 0, 0, 1, 1, 1, 1]</code> |
| Line 19 · <code>query</code> | <code>[[3.5]]</code> |
| Terminal · final line | <code>fresh input 3.5 [0]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

The eight training rows and four development inputs are fixed before fitting. Every scaler or polynomial expansion belongs inside its Pipeline. The estimator and its parameters are declared before reading development errors. This exercise uses development rows for comparison and leaves the final test outside the script.

From the course folder run `python 10-supervised-learning/04-instance-based-learning/examples/10.4.1.py`. The [complete file](examples/10.4.1.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
x = np.arange(8, dtype=float).reshape(-1, 1)
y = (x[:, 0] >= 4).astype(int)
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = (x_development[:, 0] >= 4).astype(int)
model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=3))
model.fit(x, y)
prediction = model.predict(x_development)
print('development predictions', np.round(prediction, 4).tolist())
print('accuracy_score', round(accuracy_score(y_development, prediction), 4))
query = np.array([[3.5]])
print(f'fresh input {query[0, 0]:g}',  np.round(model.predict(query), 4).tolist())
```

Expected output

```text
development predictions [0, 0, 1, 1]
accuracy_score 1.0
fresh input 3.5 [0]
```

`fit` chooses values from training x and y. `predict` applies that saved choice. Square brackets select feature rows, `[:,0]` selects the first feature column, and `reshape(-1,1)` makes one feature per row. A development score summarizes the declared four rows and uses the named units. Four synthetic checks do not establish population accuracy. A missing import is resolved by installing [the chapter requirements](../requirements.txt) into the same interpreter.

<details markdown="1"><summary>Shared project comparison · identity</summary>

**Hand check on the call records.** Compare the two dates and event IDs before removing anything. Preserve both opportunities, keep them together in the split, and score both from their identical inputs.

From the course folder run `python projects/pre-call/course_cases.py identity`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (identity)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `observed_outcomes` = `[0, 1]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for row in train[2:4]:
        print(row["call_id"], row["customer_id"], row["prior_contacts"],
              row["channel"], row["subscribed_within_7d"])

</details>

<a id="lesson-10-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 10.4.1 / Steps 6–7 · Model and app · Can the closest training call have exactly the same inputs and a different label?</strong></p>

<a id="lesson-10-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

Both email rows carry identical inputs and different outcomes. A zero-distance neighbor supplies evidence without guaranteeing its label.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A zero-distance neighbor supplies evidence without guaranteeing its label.

Two users can send the same model inputs for separate events. Their identical scores remain valid responses even if their later answers differ.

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

<a id="quiz-10-4-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain why a class label differs from a calibrated probability. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.4.1.md) · [Fresh retry](practice/10.4.1.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-10-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Both email rows carry identical inputs and different outcomes. A zero-distance neighbor supplies evidence without guaranteeing its label.

**Check your understanding.** Can the closest training call have exactly the same inputs and a different label?

**Try it.** Two nearest training calls have identical inputs and opposite outcomes. What should you inspect before trusting a one-neighbor decision?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-4-1)

**You’re ready to continue when you can inspect neighboring observations and their outcomes before trusting a prediction** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.5 · Probabilistic Models](../05-probabilistic-models/README.md#use-a-probability-model-for-the-observed-features). There you will combine class frequency and feature evidence in a probabilistic classifier.

<!-- learning-navigation: start 10.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 15 of 23 in this chapter**
> 📍 Course step 198 of 579 · Current lesson 10.4.1
>
> **[Next → 10.5 Use a probability model for the observed features](../05-probabilistic-models/README.md#use-a-probability-model-for-the-observed-features)**
>
> [← Previous · 10.4 Use stored examples as the prediction rule](README.md#use-stored-examples-as-the-prediction-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-4-1)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/04-instance-based-learning/figures/10.4.1.png)

<!-- learning-navigation: end 10.4.1 bottom -->
