<!-- node-id: 10.2.5; role: section -->
# Distinguish count responses from multiple outputs

**By the end of this unit, you can specify whether a prediction concerns one count, several outputs or uncertainty.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → [10.2 Linear Models for Regression](README.md#a-fitted-line-on-measured-inputs) → 10.2.5 Count, Multi-Output and Uncertainty-Aware Regression

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10.2 · Linear Models for Regression](README.md#a-fitted-line-on-measured-inputs) introduces how to read a prediction and its units from a fitted straight line.

**Before you start.** A coefficient is a multiplier for one input. An intercept is the starting value added even when inputs are zero. [Revisit 2.1 · Linear Algebra](../../02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Distinguish count responses from multiple outputs](#lesson-10-2-5-part-1) · [2. Work it out · Specify whether a prediction concerns one count, several outputs or uncertainty](#lesson-10-2-5-part-2) · [3. Model and app · Does a count among the inputs make count regression the right model?](#lesson-10-2-5-part-3) · [Practice and answers](#lesson-10-2-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 8 of 23 in this chapter**
> 📍 Course step 191 of 579 · Current lesson 10.2.5
>
> **[Next → 10.2.6 Return a transformed target to currency units](06-return-a-transformed-target-to-currency-units.md#return-a-transformed-target-to-currency-units)**
>
> [← Previous · 10.2.4 Reduce sensitivity to one large residual](04-reduce-sensitivity-to-one-large-residual.md#reduce-sensitivity-to-one-large-residual)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-2-5)

<!-- learning-navigation: end 10.2.5 top -->

</details>

<a id="lesson-10-2-5-part-1"></a>

<p class="lesson-band"><strong>Section 10.2.5 / Steps 1–3 · Distinguish count responses from multiple outputs</strong></p>

<a id="lesson-10-2-5-step-1"></a>

## 1. Introduction: build intuition

A subscription flag, a number of future calls and a plausible range of durations answer different questions. Does a count among the inputs make count regression the right model?

Prior contacts is a count supplied as input.

<a id="lesson-10-2-5-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

Poisson regression uses a log link for the expected count and a Poisson variance assumption. Negative binomial permits extra count variability under its distribution. Compare their residuals and held-out count errors on the same permitted rows. Several input columns with one answer are multiple regression. Two answer columns form a multi-output problem. A multi-output array does not by itself establish shared-task learning or calibrated uncertainty. Bayesian regression and Gaussian processes appear in Chapter 34; censoring changes the observation model in Chapter 35.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-2-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a fitted relationship to predict the specified numerical target. Change the evaluation and response if the user instead needs categories or several outputs.

Choose a count response for nonnegative event totals. Use multi-output modeling when one opportunity has several distinct targets.

<a id="lesson-10-2-5-part-2"></a>

<p class="lesson-band"><strong>Section 10.2.5 / Steps 4–5 · Work it out · Specify whether a prediction concerns one count, several outputs or uncertainty</strong></p>

<a id="lesson-10-2-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.2.5.](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.5.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

<a id="lesson-10-2-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A subscription flag, a number of future calls and a plausible range of durations answer different questions. Use this case to specify whether a prediction concerns one count, several outputs or uncertainty.

**Worked reasoning.** Write the required output and its unit before choosing a regression model.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.2.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 8 · <code>x</code> | <code>[[0], [1], [2], [3], [4], [5], [6], [7]]</code> |
| Line 9 · <code>y</code> | <code>[3, 5, 7, 9, 11, 13, 15, 17]</code> |
| Line 17 · <code>query</code> | <code>[[3.5]]</code> |
| Terminal · final line | <code>fresh input 3.5 [8.9412]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

The eight training rows and four development inputs are fixed before fitting. Every scaler or polynomial expansion belongs inside its Pipeline. The estimator and its parameters are declared before reading development errors. This exercise uses development rows for comparison and leaves the final test outside the script.

From the course folder run `python 10-supervised-learning/02-linear-models-for-regression/examples/10.2.5.py`. The [complete file](examples/10.2.5.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.linear_model import PoissonRegressor
from sklearn.metrics import mean_absolute_error
x = np.arange(8, dtype=float).reshape(-1, 1)
y = 2 * x[:, 0] + 3
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = 2 * x_development[:, 0] + 3
model = PoissonRegressor(alpha=0.1, max_iter=1000)
model.fit(x, y)
prediction = model.predict(x_development)
print('development predictions', np.round(prediction, 4).tolist())
print('mean_absolute_error', round(mean_absolute_error(y_development, prediction), 4))
query = np.array([[3.5]])
print(f'fresh input {query[0, 0]:g}',  np.round(model.predict(query), 4).tolist())
```

Expected output

```text
development predictions [4.7783, 7.2559, 11.018, 16.7307]
mean_absolute_error 0.8088
fresh input 3.5 [8.9412]
```

`fit` chooses values from training x and y. `predict` applies that saved choice. Square brackets select feature rows, `[:,0]` selects the first feature column, and `reshape(-1,1)` makes one feature per row. A development score summarizes the declared four rows and uses the named units. Four synthetic checks do not establish population accuracy. A missing import is resolved by installing [the chapter requirements](../requirements.txt) into the same interpreter.

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-10-2-5-part-3"></a>

<p class="lesson-band"><strong>Section 10.2.5 / Steps 6–7 · Model and app · Does a count among the inputs make count regression the right model?</strong></p>

<a id="lesson-10-2-5-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Prior contacts is a count supplied as input. The output is one yes-or-no event, so it calls for a different loss than predicting several future counts.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-2-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

The output is one yes-or-no event, so it calls for a different loss than predicting several future counts.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-10-2-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain which units the prediction uses and which rows selected its coefficients. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.2.5.md) · [Fresh retry](practice/10.2.5.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)

[Fit count candidates and inspect measured residuals with uncertainty](../labs/README.md)

<a id="lesson-10-2-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Prior contacts is a count supplied as input. The output is one yes-or-no event, so it calls for a different loss than predicting several future counts.

**Check your understanding.** Does a count among the inputs make count regression the right model?

**Try it.** Would predicting the number of future contacts require the same target as predicting both contact count and duration?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-2-5)

**You’re ready to continue when you can specify whether a prediction concerns one count, several outputs or uncertainty** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.2.6 · Transform a Target and Return to Its Original Units](06-return-a-transformed-target-to-currency-units.md#return-a-transformed-target-to-currency-units). There you will return a transformed prediction to the units the user expects.

<!-- learning-navigation: start 10.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 8 of 23 in this chapter**
> 📍 Course step 191 of 579 · Current lesson 10.2.5
>
> **[Next → 10.2.6 Return a transformed target to currency units](06-return-a-transformed-target-to-currency-units.md#return-a-transformed-target-to-currency-units)**
>
> [← Previous · 10.2.4 Reduce sensitivity to one large residual](04-reduce-sensitivity-to-one-large-residual.md#reduce-sensitivity-to-one-large-residual)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-2-5)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.5.png)

<!-- learning-navigation: end 10.2.5 bottom -->
