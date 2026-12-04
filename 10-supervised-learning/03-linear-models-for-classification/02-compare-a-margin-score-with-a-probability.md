<!-- node-id: 10.3.2; role: section -->
# Compare a margin score with a probability

**By the end of this unit, you can tell whether a linear classifier returns a margin or a probability.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → [10.3 Linear Models for Classification](README.md#predict-an-event-before-choosing-an-action) → 10.3.2 Other Linear Classifiers

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10.3 · Linear Models for Classification](README.md#predict-an-event-before-choosing-an-action) introduces how to separate a classifier’s numerical score from its chosen action.

**Before you start.** Supervised learning uses input rows with known answers. Regression predicts a number; classification predicts a category or its probability. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Compare a margin score with a probability](#lesson-10-3-2-part-1) · [2. Work it out · Tell whether a linear classifier returns a margin or a probability](#lesson-10-3-2-part-2) · [3. Model and app · Can a signed margin be displayed as a percentage directly?](#lesson-10-3-2-part-3) · [Practice and answers](#lesson-10-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 13 of 23 in this chapter**
> 📍 Course step 196 of 579 · Current lesson 10.3.2
>
> **[Next → 10.4 Use stored examples as the prediction rule](../04-instance-based-learning/README.md#use-stored-examples-as-the-prediction-rule)**
>
> [← Previous · 10.3.1 Trace logistic probability and its cutoff](01-trace-logistic-probability-and-its-cutoff.md#trace-logistic-probability-and-its-cutoff)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-3-2)

<!-- learning-navigation: end 10.3.2 top -->

</details>

<a id="lesson-10-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 10.3.2 / Steps 1–3 · Compare a margin score with a probability</strong></p>

<a id="lesson-10-3-2-step-1"></a>

## 1. Introduction: build intuition

A signed margin of −2 can indicate a side of the decision boundary. Can a signed margin be displayed as a percentage directly?

A large signed margin means a point is farther from a decision boundary.

<a id="lesson-10-3-2-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

The perceptron updates its linear rule after a classification mistake. It is an early neural-learning rule. Its decision_function is a margin score. A positive score selects the positive class under this interface, and the magnitude has no automatic probability interpretation. Linear SVMs optimize a different margin objective. LDA fits class-conditional Gaussian assumptions and applies Bayes' rule.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Fit supervised models when reference answers are available. Without outcome labels you can explore patterns but cannot measure supervised prediction error.

Use margins for separation or ranking. A percentage display requires a separately justified probability interpretation.

<a id="lesson-10-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 10.3.2 / Steps 4–5 · Work it out · Tell whether a linear classifier returns a margin or a probability</strong></p>

<a id="lesson-10-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.3.2.](../../assets/figures/10-supervised-learning/03-linear-models-for-classification/figures/10.3.2.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

<a id="lesson-10-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A signed margin of −2 can indicate a side of the decision boundary. Use this case to tell whether a linear classifier returns a margin or a probability.

**Worked reasoning.** A probability cannot be negative. Check the output definition before adding a percent sign.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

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

From the course folder run `python 10-supervised-learning/03-linear-models-for-classification/examples/10.3.2.py`. The [complete file](examples/10.3.2.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.linear_model import Perceptron
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score
x = np.arange(8, dtype=float).reshape(-1, 1)
y = (x[:, 0] >= 4).astype(int)
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = (x_development[:, 0] >= 4).astype(int)
model = make_pipeline(StandardScaler(), Perceptron(random_state=7, max_iter=1000))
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

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-10-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 10.3.2 / Steps 6–7 · Model and app · Can a signed margin be displayed as a percentage directly?</strong></p>

<a id="lesson-10-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

A large signed margin means a point is farther from a decision boundary. Displaying a percentage requires a separately checked probability conversion.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Displaying a percentage requires a separately checked probability conversion.

The browser rounds only for display. The backend compares the unrounded probability to the saved cutoff before returning the action.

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

<a id="quiz-10-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain why a class label differs from a calibrated probability. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.3.2.md) · [Fresh retry](practice/10.3.2.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)

<a id="lesson-10-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A large signed margin means a point is farther from a decision boundary. Displaying a percentage requires a separately checked probability conversion.

**Check your understanding.** Can a signed margin be displayed as a percentage directly?

**Try it.** An alternative model gives a call a margin of 2. Can the browser label that value “200% chance”?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-3-2)

**You’re ready to continue when you can tell whether a linear classifier returns a margin or a probability** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.4 · Instance-Based Learning](../04-instance-based-learning/README.md#use-stored-examples-as-the-prediction-rule). There you will calculate a neighbor-based prediction from stored examples.

<!-- learning-navigation: start 10.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 13 of 23 in this chapter**
> 📍 Course step 196 of 579 · Current lesson 10.3.2
>
> **[Next → 10.4 Use stored examples as the prediction rule](../04-instance-based-learning/README.md#use-stored-examples-as-the-prediction-rule)**
>
> [← Previous · 10.3.1 Trace logistic probability and its cutoff](01-trace-logistic-probability-and-its-cutoff.md#trace-logistic-probability-and-its-cutoff)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-3-2)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/03-linear-models-for-classification/figures/10.3.2.png)

<!-- learning-navigation: end 10.3.2 bottom -->
