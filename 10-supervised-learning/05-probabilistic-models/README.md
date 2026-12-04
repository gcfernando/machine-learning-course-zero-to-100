<!-- node-id: 10.5; role: topic -->
# Use a probability model for the observed features

**By the end of this unit, you can combine class frequency and feature evidence in a probabilistic classifier.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → 10.5 Probabilistic Models

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 10.5.1 | Section | [Inspect the conditional-independence assumption](01-inspect-the-conditional-independence-assumption.md#inspect-the-conditional-independence-assumption) |
| 10.5.2 | Section | [Compare a shared covariance with separate class covariance](02-compare-a-shared-covariance-with-separate-class-covariance.md#compare-a-shared-covariance-with-separate-class-covariance) |

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10 · Supervised Learning](../README.md#supervised-learning) introduces how to explain what a supervised model can predict when equal inputs have different observed answers.

**Before you start.** Supervised learning uses input rows with known answers. Regression predicts a number; classification predicts a category or its probability. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Use a probability model for the observed features](#lesson-10-5-part-1) · [2. Work it out · Combine class frequency and feature evidence in a probabilistic classifier](#lesson-10-5-part-2) · [3. Model and app · Which probability reverses the order of channel and outcome?](#lesson-10-5-part-3) · [Practice and answers](#lesson-10-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 16 of 23 in this chapter**
> 📍 Course step 199 of 579 · Current lesson 10.5
>
> **[Next → 10.5.1 Inspect the conditional-independence assumption](01-inspect-the-conditional-independence-assumption.md#inspect-the-conditional-independence-assumption)**
>
> [← Previous · 10.4.1 Inspect the nearest neighbors before trusting a prediction](../04-instance-based-learning/01-inspect-the-nearest-neighbors-before-trusting-a-prediction.md#inspect-the-nearest-neighbors-before-trusting-a-prediction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-5)

<!-- learning-navigation: end 10.5 top -->

</details>

<a id="lesson-10-5-part-1"></a>

<p class="lesson-band"><strong>Topic 10.5 / Steps 1–3 · Use a probability model for the observed features</strong></p>

<a id="lesson-10-5-step-1"></a>

## 1. Introduction: build intuition

If two classes make the observed features equally likely, the more frequent class starts with more probability. Which probability reverses the order of channel and outcome?

Separate the chance of subscription from the chance of observing a particular channel given subscription.

<a id="lesson-10-5-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

A generative classifier models how features vary within each class, then combines class likelihoods with prior frequencies. The posterior depends on both pieces. Changing class proportions can change a decision even if the feature likelihoods stay fixed. A model's probability output needs a reliability check on representative data.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Fit supervised models when reference answers are available. Without outcome labels you can explore patterns but cannot measure supervised prediction error.

Use a probabilistic feature model when its distributional assumptions are plausible enough for the task.

<a id="lesson-10-5-part-2"></a>

<p class="lesson-band"><strong>Topic 10.5 / Steps 4–5 · Work it out · Combine class frequency and feature evidence in a probabilistic classifier</strong></p>

<a id="lesson-10-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Filtering to email leaves two events here, with different outcomes. Filtering to subscriptions leaves one phone and one email event.

**Miniature example.**

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.5.](../../assets/figures/10-supervised-learning/05-probabilistic-models/figures/10.5.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

<a id="lesson-10-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If two classes make the observed features equally likely, the more frequent class starts with more probability. Use this case to combine class frequency and feature evidence in a probabilistic classifier.

**Worked reasoning.** Record these initial frequencies before comparing the feature evidence.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 8 · <code>x</code> | <code>[[0], [1], [2], [3], [4], [5], [6], [7]]</code> |
| Line 9 · <code>y</code> | <code>[0, 0, 0, 0, 1, 1, 1, 1]</code> |
| Line 17 · <code>query</code> | <code>[[3.5]]</code> |
| Terminal · final line | <code>fresh input 3.5 [0]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

The eight training rows and four development inputs are fixed before fitting. Every scaler or polynomial expansion belongs inside its Pipeline. The estimator and its parameters are declared before reading development errors. This exercise uses development rows for comparison and leaves the final test outside the script.

From the course folder run `python 10-supervised-learning/05-probabilistic-models/examples/10.5.py`. The [complete file](examples/10.5.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score
x = np.arange(8, dtype=float).reshape(-1, 1)
y = (x[:, 0] >= 4).astype(int)
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = (x_development[:, 0] >= 4).astype(int)
model = GaussianNB()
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

<details markdown="1"><summary>Shared project comparison · conditional</summary>

**Hand check on the call records.** In the entire training group, 15 of 48 emails led to a subscription. The fraction is 15/48 = 0.3125. Among all 28 subscriptions, the fraction from email is 15/28 ≈ 0.536.

From the course folder run `python projects/pre-call/course_cases.py conditional`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (conditional)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `positive_given_email` = `0.3125`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    email = [r for r in train if r["channel"] == "email"]
    positive = [r for r in train if r["subscribed_within_7d"] == 1]
    both = sum(r["subscribed_within_7d"] for r in email)
    print(both / len(email), both / len(positive))

</details>

<a id="lesson-10-5-part-3"></a>

<p class="lesson-band"><strong>Topic 10.5 / Steps 6–7 · Model and app · Which probability reverses the order of channel and outcome?</strong></p>

<a id="lesson-10-5-step-6"></a>

## 6. Show how to apply the concept to a model

Separate the chance of subscription from the chance of observing a particular channel given subscription.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Separate the chance of subscription from the chance of observing a particular channel given subscription.

Selecting email changes a model input. The answer is the estimate for this count and channel, not the fraction of subscribers who happened to use email.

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

<a id="quiz-10-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain why a class label differs from a calibrated probability. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.5.md) · [Fresh retry](practice/10.5.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [10.5.1 Inspect the conditional-independence assumption](01-inspect-the-conditional-independence-assumption.md)
- [10.5.2 Compare a shared covariance with separate class covariance](02-compare-a-shared-covariance-with-separate-class-covariance.md)

<a id="lesson-10-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Separate the chance of subscription from the chance of observing a particular channel given subscription.

**Check your understanding.** Which probability reverses the order of channel and outcome?

**Try it.** A probabilistic classifier compares how likely a caller’s features are under each outcome class. What other quantity enters the class comparison?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-5)

**You’re ready to continue when you can combine class frequency and feature evidence in a probabilistic classifier** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.5.1 · Naive Bayes](01-inspect-the-conditional-independence-assumption.md#inspect-the-conditional-independence-assumption). There you will recognize when duplicated evidence violates a naive Bayes assumption.

<!-- learning-navigation: start 10.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 16 of 23 in this chapter**
> 📍 Course step 199 of 579 · Current lesson 10.5
>
> **[Next → 10.5.1 Inspect the conditional-independence assumption](01-inspect-the-conditional-independence-assumption.md#inspect-the-conditional-independence-assumption)**
>
> [← Previous · 10.4.1 Inspect the nearest neighbors before trusting a prediction](../04-instance-based-learning/01-inspect-the-nearest-neighbors-before-trusting-a-prediction.md#inspect-the-nearest-neighbors-before-trusting-a-prediction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-5)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/05-probabilistic-models/figures/10.5.png)

<!-- learning-navigation: end 10.5 bottom -->
