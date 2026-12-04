<!-- node-id: 10.3.1; role: section -->
# Trace logistic probability and its cutoff

**By the end of this unit, you can convert a zero logistic score to a probability and compare it with a cutoff.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → [10.3 Linear Models for Classification](README.md#predict-an-event-before-choosing-an-action) → 10.3.1 Logistic Regression

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10.3 · Linear Models for Classification](README.md#predict-an-event-before-choosing-an-action) introduces how to separate a classifier’s numerical score from its chosen action.

**Before you start.** Supervised learning uses input rows with known answers. Regression predicts a number; classification predicts a category or its probability. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Trace logistic probability and its cutoff](#lesson-10-3-1-part-1) · [2. Work it out · Convert a zero logistic score to a probability and compare it with a cutoff](#lesson-10-3-1-part-2) · [3. Model and app · Which returned field can change when only the cutoff moves?](#lesson-10-3-1-part-3) · [Practice and answers](#lesson-10-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 12 of 23 in this chapter**
> 📍 Course step 195 of 579 · Current lesson 10.3.1
>
> **[Next → 10.3.2 Compare a margin score with a probability](02-compare-a-margin-score-with-a-probability.md#compare-a-margin-score-with-a-probability)**
>
> [← Previous · 10.3 Predict an event before choosing an action](README.md#predict-an-event-before-choosing-an-action)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-3-1)

<!-- learning-navigation: end 10.3.1 top -->

</details>

<a id="lesson-10-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 10.3.1 / Steps 1–3 · Trace logistic probability and its cutoff</strong></p>

<a id="lesson-10-3-1-step-1"></a>

## 1. Introduction: build intuition

In the logistic formula, the exponential of zero is one. Which returned field can change when only the cutoff moves?

Move a cutoff while keeping the fitted probability fixed.

<a id="lesson-10-3-1-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

The sigmoid maps a real score z to one divided by one plus exp of minus z. At z=0 its value is 0.5. The linear score represents log odds under this model. Training minimizes log loss with a declared regularization penalty. Softmax extends the conditional model to mutually exclusive classes. Probabilities near zero for a true event incur a large log-loss penalty. A linear boundary can miss nonlinear relationships and calibration can degrade after resampling or deployment shift.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Fit supervised models when reference answers are available. Without outcome labels you can explore patterns but cannot measure supervised prediction error.

Use logistic probabilities with a declared calibration and cutoff policy. Raw scores and final decisions have different interpretations.

<a id="lesson-10-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 10.3.1 / Steps 4–5 · Work it out · Convert a zero logistic score to a probability and compare it with a cutoff</strong></p>

<a id="lesson-10-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.3.1.](../../assets/figures/10-supervised-learning/03-linear-models-for-classification/figures/10.3.1.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

<a id="lesson-10-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** In the logistic formula, the exponential of zero is one. Use this case to convert a zero logistic score to a probability and compare it with a cutoff.

**Worked reasoning.** At score zero the probability is one divided by two. Compare that probability with the declared policy cutoff.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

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

From the course folder run `python 10-supervised-learning/03-linear-models-for-classification/examples/10.3.1.py`. The [complete file](examples/10.3.1.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score
x = np.arange(8, dtype=float).reshape(-1, 1)
y = (x[:, 0] >= 4).astype(int)
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = (x_development[:, 0] >= 4).astype(int)
model = make_pipeline(StandardScaler(), LogisticRegression(C=0.5))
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

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-10-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 10.3.1 / Steps 6–7 · Model and app · Which returned field can change when only the cutoff moves?</strong></p>

<a id="lesson-10-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Move a cutoff while keeping the fitted probability fixed. The returned action can change before the percentage on the screen does.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The returned action can change before the percentage on the screen does.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="quiz-10-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain why a class label differs from a calibrated probability. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.3.1.md) · [Fresh retry](practice/10.3.1.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-10-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Move a cutoff while keeping the fitted probability fixed. The returned action can change before the percentage on the screen does.

**Check your understanding.** Which returned field can change when only the cutoff moves?

**Try it.** For a miniature logistic score of zero, calculate its uncalibrated probability and compare it with a cutoff of 0.6.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-3-1)

**You’re ready to continue when you can convert a zero logistic score to a probability and compare it with a cutoff** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.3.2 · Other Linear Classifiers](02-compare-a-margin-score-with-a-probability.md#compare-a-margin-score-with-a-probability). There you will tell whether a linear classifier returns a margin or a probability.

<!-- learning-navigation: start 10.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 12 of 23 in this chapter**
> 📍 Course step 195 of 579 · Current lesson 10.3.1
>
> **[Next → 10.3.2 Compare a margin score with a probability](02-compare-a-margin-score-with-a-probability.md#compare-a-margin-score-with-a-probability)**
>
> [← Previous · 10.3 Predict an event before choosing an action](README.md#predict-an-event-before-choosing-an-action)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-3-1)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/03-linear-models-for-classification/figures/10.3.1.png)

<!-- learning-navigation: end 10.3.1 bottom -->
