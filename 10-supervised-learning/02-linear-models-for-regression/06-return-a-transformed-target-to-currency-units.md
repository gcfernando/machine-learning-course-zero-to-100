<!-- node-id: 10.2.6; role: section -->
# Return a transformed target to currency units

**By the end of this unit, you can return a transformed prediction to the units the user expects.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → [10.2 Linear Models for Regression](README.md#a-fitted-line-on-measured-inputs) → 10.2.6 Transform a Target and Return to Its Original Units

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10.2 · Linear Models for Regression](README.md#a-fitted-line-on-measured-inputs) introduces how to read a prediction and its units from a fitted straight line.

**Before you start.** A coefficient is a multiplier for one input. An intercept is the starting value added even when inputs are zero. [Revisit 2.1 · Linear Algebra](../../02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Return a transformed target to currency units](#lesson-10-2-6-part-1) · [2. Work it out · Return a transformed prediction to the units the user expects](#lesson-10-2-6-part-2) · [3. Model and app · Should you exponentiate the subscription probability for display?](#lesson-10-2-6-part-3) · [Practice and answers](#lesson-10-2-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.2.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 9 of 23 in this chapter**
> 📍 Course step 192 of 579 · Current lesson 10.2.6
>
> **[Next → 10.2.7 Combine occurrence and positive count size](07-combine-occurrence-and-positive-count-size.md#combine-occurrence-and-positive-count-size)**
>
> [← Previous · 10.2.5 Distinguish count responses from multiple outputs](05-distinguish-count-responses-from-multiple-outputs.md#distinguish-count-responses-from-multiple-outputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-2-6)

<!-- learning-navigation: end 10.2.6 top -->

</details>

<a id="lesson-10-2-6-part-1"></a>

<p class="lesson-band"><strong>Section 10.2.6 / Steps 1–3 · Return a transformed target to currency units</strong></p>

<a id="lesson-10-2-6-step-1"></a>

## 1. Introduction: build intuition

If the model predicts log(1 + cost), exponentiating recovers 1 + cost. Should you exponentiate the subscription probability for display?

A probability has no currency unit.

<a id="lesson-10-2-6-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

A predicted log1p price must pass through expm1 to become a price again. log1p and expm1 are a matched pair. The example's response is in SEK, and its reported absolute error is in SEK after inversion. Compare with an original-price model on identical development rows. A conditional mean on log scale back-transforms to a different quantity from the mean on the original scale. Jensen's inequality motivates a bias correction only under a stated model and validation procedure.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-2-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a fitted relationship to predict the specified numerical target. Change the evaluation and response if the user instead needs categories or several outputs.

Transform a skewed target only with a documented inverse and a metric on the scale the client uses.

<a id="lesson-10-2-6-part-2"></a>

<p class="lesson-band"><strong>Section 10.2.6 / Steps 4–5 · Work it out · Return a transformed prediction to the units the user expects</strong></p>

<a id="lesson-10-2-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.2.6.](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.6.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

<a id="lesson-10-2-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the model predicts log(1 + cost), exponentiating recovers 1 + cost. Use this case to return a transformed prediction to the units the user expects.

**Worked reasoning.** Subtract one more before displaying the estimated cost.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.2.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 9 · <code>x</code> | <code>[[0], [1], [2], [3], [4], [5], [6], [7]]</code> |
| Line 11 · <code>x_development</code> | <code>[[0.5], [2.5], [4.5], [6.5]]</code> |
| Line 18 · <code>query</code> | <code>[[3.5]]</code> |
| Terminal · final line | <code>fresh input 3.5 [13.8797]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

The eight training rows and four development inputs are fixed before fitting. Every scaler or polynomial expansion belongs inside its Pipeline. The estimator and its parameters are declared before reading development errors. This exercise uses development rows for comparison and leaves the final test outside the script.

From the course folder run `python 10-supervised-learning/02-linear-models-for-regression/examples/10.2.6.py`. The [complete file](examples/10.2.6.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.compose import TransformedTargetRegressor
from sklearn.metrics import mean_absolute_error
x = np.arange(8, dtype=float).reshape(-1, 1)
y = np.expm1(0.2 * x[:, 0] + 2)
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = np.expm1(0.2 * x_development[:, 0] + 2)
model = TransformedTargetRegressor(regressor=LinearRegression(), func=np.log1p, inverse_func=np.expm1)
model.fit(x, y)
prediction = model.predict(x_development)
print('development predictions', np.round(prediction, 4).tolist())
print('mean_absolute_error', round(mean_absolute_error(y_development, prediction), 4))
query = np.array([[3.5]])
print(f'fresh input {query[0, 0]:g}',  np.round(model.predict(query), 4).tolist())
```

Expected output

```text
development predictions [7.1662, 11.1825, 17.1741, 26.1126]
mean_absolute_error 0.0
fresh input 3.5 [13.8797]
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

<a id="lesson-10-2-6-part-3"></a>

<p class="lesson-band"><strong>Section 10.2.6 / Steps 6–7 · Model and app · Should you exponentiate the subscription probability for display?</strong></p>

<a id="lesson-10-2-6-step-6"></a>

## 6. Show how to apply the concept to a model

A probability has no currency unit. The client multiplies by 100 for display and never exponentiates this response.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-2-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

The client multiplies by 100 for display and never exponentiates this response.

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

<a id="quiz-10-2-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain which units the prediction uses and which rows selected its coefficients. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.2.6.md) · [Fresh retry](practice/10.2.6.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)

<a id="lesson-10-2-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A probability has no currency unit. The client multiplies by 100 for display and never exponentiates this response.

**Check your understanding.** Should you exponentiate the subscription probability for display?

**Try it.** A cost model predicts log(1 + cost). If its predicted value is log(11), what currency amount should the display show?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-2-6)

**You’re ready to continue when you can return a transformed prediction to the units the user expects** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.2.7 · Model Counts With Many Zeros](07-combine-occurrence-and-positive-count-size.md#combine-occurrence-and-positive-count-size). There you will combine the chance of any event with the expected count when events occur.

<!-- learning-navigation: start 10.2.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 9 of 23 in this chapter**
> 📍 Course step 192 of 579 · Current lesson 10.2.6
>
> **[Next → 10.2.7 Combine occurrence and positive count size](07-combine-occurrence-and-positive-count-size.md#combine-occurrence-and-positive-count-size)**
>
> [← Previous · 10.2.5 Distinguish count responses from multiple outputs](05-distinguish-count-responses-from-multiple-outputs.md#distinguish-count-responses-from-multiple-outputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-2-6)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.6.png)

<!-- learning-navigation: end 10.2.6 bottom -->
