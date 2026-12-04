<!-- node-id: 10.2; role: topic -->
# A fitted line on measured inputs

**By the end of this unit, you can read a prediction and its units from a fitted straight line.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → 10.2 Linear Models for Regression

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 10.2.1 | Section | [Fit linear regression with a stable solver](01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver) |
| 10.2.2 | Section | [Expand a polynomial feature inside the pipeline](02-expand-a-polynomial-feature-inside-the-pipeline.md#expand-a-polynomial-feature-inside-the-pipeline) |
| 10.2.3 | Section | [Shrink a coefficient using training-fold evidence](03-shrink-a-coefficient-using-training-fold-evidence.md#shrink-a-coefficient-using-training-fold-evidence) |
| 10.2.4 | Section | [Reduce sensitivity to one large residual](04-reduce-sensitivity-to-one-large-residual.md#reduce-sensitivity-to-one-large-residual) |
| 10.2.5 | Section | [Distinguish count responses from multiple outputs](05-distinguish-count-responses-from-multiple-outputs.md#distinguish-count-responses-from-multiple-outputs) |
| 10.2.6 | Section | [Return a transformed target to currency units](06-return-a-transformed-target-to-currency-units.md#return-a-transformed-target-to-currency-units) |
| 10.2.7 | Section | [Combine occurrence and positive count size](07-combine-occurrence-and-positive-count-size.md#combine-occurrence-and-positive-count-size) |

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10 · Supervised Learning](../README.md#supervised-learning) introduces how to explain what a supervised model can predict when equal inputs have different observed answers.

**Before you start.** A coefficient is a multiplier for one input. An intercept is the starting value added even when inputs are zero. [Revisit 2.1 · Linear Algebra](../../02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. A fitted line on measured inputs](#lesson-10-2-part-1) · [2. Work it out · Read a prediction and its units from a fitted straight line](#lesson-10-2-part-2) · [3. Model and app · Why would a straight-line prediction be awkward as a percentage?](#lesson-10-2-part-3) · [Practice and answers](#lesson-10-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 3 of 23 in this chapter**
> 📍 Course step 186 of 579 · Current lesson 10.2
>
> **[Next → 10.2.1 Fit linear regression with a stable solver](01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)**
>
> [← Previous · 10.1 Regression baseline](../01-baselines/README.md#regression-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-2)

<!-- learning-navigation: end 10.2 top -->

</details>

<a id="lesson-10-2-part-1"></a>

<p class="lesson-band"><strong>Topic 10.2 / Steps 1–3 · A fitted line on measured inputs</strong></p>

<a id="lesson-10-2-step-1"></a>

## 1. Introduction: build intuition

A miniature line adds two minutes for each additional contact. Why would a straight-line prediction be awkward as a percentage?

A line can predict a numerical amount outside its observed range.

<a id="lesson-10-2-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

The synthetic relation is y equals two times x plus three. For x=2 the observed value is seven. Increasing x by one increases the response by two. With multiple features, each coefficient describes a conditional change while holding the others fixed. Prediction and causal interpretation require different assumptions.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a fitted relationship to predict the specified numerical target. Change the evaluation and response if the user instead needs categories or several outputs.

Fit a line when a simple slope is a plausible approximation. Inspect residuals for curvature or changing spread.

<a id="lesson-10-2-part-2"></a>

<p class="lesson-band"><strong>Topic 10.2 / Steps 4–5 · Work it out · Read a prediction and its units from a fitted straight line</strong></p>

<a id="lesson-10-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The four labels include two zeros and two ones. A shared probability guess incurs different errors on those outcomes.

![Four outcomes trace the error as the constant probability changes](../../assets/figures/pre-call/four-call-loss.png)

*Four outcomes trace the error as the constant probability changes.*

**Miniature example.**

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.2.](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

<a id="lesson-10-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A miniature line adds two minutes for each additional contact. Use this case to read a prediction and its units from a fitted straight line.

**Worked reasoning.** Moving from one to two contacts adds two minutes, whatever fixed starting value the line uses.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 8 · <code>x</code> | <code>[[0], [1], [2], [3], [4], [5], [6], [7]]</code> |
| Line 9 · <code>y</code> | <code>[3, 5, 7, 9, 11, 13, 15, 17]</code> |
| Line 17 · <code>query</code> | <code>[[3.5]]</code> |
| Terminal · final line | <code>fresh input 3.5 [10.0]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

The eight training rows and four development inputs are fixed before fitting. Every scaler or polynomial expansion belongs inside its Pipeline. The estimator and its parameters are declared before reading development errors. This exercise uses development rows for comparison and leaves the final test outside the script.

From the course folder run `python 10-supervised-learning/02-linear-models-for-regression/examples/10.2.py`. The [complete file](examples/10.2.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
x = np.arange(8, dtype=float).reshape(-1, 1)
y = 2 * x[:, 0] + 3
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = 2 * x_development[:, 0] + 3
model = LinearRegression()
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
fresh input 3.5 [10.0]
```

`fit` chooses values from training x and y. `predict` applies that saved choice. Square brackets select feature rows, `[:,0]` selects the first feature column, and `reshape(-1,1)` makes one feature per row. A development score summarizes the declared four rows and uses the named units. Four synthetic checks do not establish population accuracy. A missing import is resolved by installing [the chapter requirements](../requirements.txt) into the same interpreter.

<details markdown="1"><summary>Shared project comparison · loss</summary>

**Hand check on the call records.** Start at 0.25. For the two ones the squared error is 0.5625 each; for the zeros it is 0.0625 each. The mean is 0.3125. A step of 0.25 against slope −0.5 raises the guess to 0.375 and lowers the mean to 0.265625.

From the course folder run `python projects/pre-call/course_cases.py loss`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (loss)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `after` = `0.265625`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [r["subscribed_within_7d"] for r in train[:4]]
    for guess in (0.25, 0.375, 0.5):
        error = sum((guess - flag) ** 2 for flag in flags) / len(flags)
        print(guess, error)

</details>

<a id="lesson-10-2-part-3"></a>

<p class="lesson-band"><strong>Topic 10.2 / Steps 6–7 · Model and app · Why would a straight-line prediction be awkward as a percentage?</strong></p>

<a id="lesson-10-2-step-6"></a>

## 6. Show how to apply the concept to a model

A line can predict a numerical amount outside its observed range. For a yes-or-no outcome we need a probability between zero and one.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

For a yes-or-no outcome we need a probability between zero and one.

Training updates happen offline. Pressing the prediction button computes a forward score with fixed parameters and does not compute a new gradient.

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

<a id="quiz-10-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain which units the prediction uses and which rows selected its coefficients. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.2.md) · [Fresh retry](practice/10.2.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [10.2.1 Fit linear regression with a stable solver](01-fit-linear-regression-with-a-stable-solver.md)
- [10.2.2 Expand a polynomial feature inside the pipeline](02-expand-a-polynomial-feature-inside-the-pipeline.md)
- [10.2.3 Shrink a coefficient using training-fold evidence](03-shrink-a-coefficient-using-training-fold-evidence.md)
- [10.2.4 Reduce sensitivity to one large residual](04-reduce-sensitivity-to-one-large-residual.md)
- [10.2.5 Distinguish count responses from multiple outputs](05-distinguish-count-responses-from-multiple-outputs.md)
- [10.2.6 Return a transformed target to currency units](06-return-a-transformed-target-to-currency-units.md)
- [10.2.7 Combine occurrence and positive count size](07-combine-occurrence-and-positive-count-size.md)

<a id="lesson-10-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A line can predict a numerical amount outside its observed range. For a yes-or-no outcome we need a probability between zero and one.

**Check your understanding.** Why would a straight-line prediction be awkward as a percentage?

**Try it.** For a miniature fitted line predicting minutes as 2 + 0.5 × prior contacts, what does one more contact do?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-2)

**You’re ready to continue when you can read a prediction and its units from a fitted straight line** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.2.1 · Linear Regression](01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver). There you will recognize when a constant column is redundant with channel indicator columns.

<!-- learning-navigation: start 10.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 3 of 23 in this chapter**
> 📍 Course step 186 of 579 · Current lesson 10.2
>
> **[Next → 10.2.1 Fit linear regression with a stable solver](01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)**
>
> [← Previous · 10.1 Regression baseline](../01-baselines/README.md#regression-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-2)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.png)

<!-- learning-navigation: end 10.2 bottom -->
