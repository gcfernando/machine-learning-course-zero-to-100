<!-- node-id: 10.7; role: topic -->
# Read a root split and its leaves

**By the end of this unit, you can trace a record through the threshold rule of a decision tree.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → 10.7 Decision Trees

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10 · Supervised Learning](../README.md#supervised-learning) introduces how to explain what a supervised model can predict when equal inputs have different observed answers.

**Before you start.** Supervised learning uses input rows with known answers. Regression predicts a number; classification predicts a category or its probability. [Revisit 4.3 · Supervised Task Types](../../04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take).

<!-- unit-reading-map -->

**In this unit**

[1. Read a root split and its leaves](#lesson-10-7-part-1) · [2. Work it out · Trace a record through the threshold rule of a decision tree](#lesson-10-7-part-2) · [3. Model and app · What determines a shallow classification tree's probability for a new call?](#lesson-10-7-part-3) · [Practice and answers](#lesson-10-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 20 of 23 in this chapter**
> 📍 Course step 203 of 579 · Current lesson 10.7
>
> **[Next → 10.8 Choose whether labels can occur together](../08-multi-class-and-multi-label-strategies/README.md#choose-whether-labels-can-occur-together)**
>
> [← Previous · 10.6 Fit a margin on a scaled feature](../06-support-vector-machines-svm/README.md#fit-a-margin-on-a-scaled-feature)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-7)

<!-- learning-navigation: end 10.7 top -->

</details>

<a id="lesson-10-7-part-1"></a>

<p class="lesson-band"><strong>Topic 10.7 / Steps 1–3 · Read a root split and its leaves</strong></p>

<a id="lesson-10-7-step-1"></a>

## 1. Introduction: build intuition

At a branch labeled count less than or equal to two, start with count two. What determines a shallow classification tree's probability for a new call?

A shallow tree splits the training calls and assigns one probability per leaf.

<a id="lesson-10-7-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

A tree asks a feature question at its root, follows branches and returns a leaf prediction. A threshold halfway between three and four separates these training labels. Gini and entropy measure class mixing, and regression trees reduce squared or absolute response error. CART builds binary trees; ID3 and C4.5 are related historical decision-tree approaches with different criteria and handling. Depth, minimum leaf size and cost-complexity pruning constrain fitting. Trees need no scale normalization for their numerical comparisons, but categorical encoding and input contracts still matter. A small input change can alter the chosen tree.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Fit supervised models when reference answers are available. Without outcome labels you can explore patterns but cannot measure supervised prediction error.

Use a tree when threshold splits are useful and interpretable. Inspect small leaves before trusting their rates.

<a id="lesson-10-7-part-2"></a>

<p class="lesson-band"><strong>Topic 10.7 / Steps 4–5 · Work it out · Trace a record through the threshold rule of a decision tree</strong></p>

<a id="lesson-10-7-step-4"></a>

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

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.7.](../../assets/figures/10-supervised-learning/07-decision-trees/figures/10.7.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

<a id="lesson-10-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** At a branch labeled count less than or equal to two, start with count two. Use this case to trace a record through the threshold rule of a decision tree.

**Worked reasoning.** Equality takes the yes branch. Count three takes the other branch.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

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

From the course folder run `python 10-supervised-learning/07-decision-trees/examples/10.7.py`. The [complete file](examples/10.7.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
x = np.arange(8, dtype=float).reshape(-1, 1)
y = (x[:, 0] >= 4).astype(int)
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = (x_development[:, 0] >= 4).astype(int)
model = DecisionTreeClassifier(max_depth=2, min_samples_leaf=2, random_state=7)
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

<a id="lesson-10-7-part-3"></a>

<p class="lesson-band"><strong>Topic 10.7 / Steps 6–7 · Model and app · What determines a shallow classification tree&#x27;s probability for a new call?</strong></p>

<a id="lesson-10-7-step-6"></a>

## 6. Show how to apply the concept to a model

Follow each split from the root using the request’s features. In this unweighted classification tree the training class fraction in the reached leaf determines its probability. Check that estimate using customers held out of fitting.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

Read its held-out error against the logistic rule.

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

<a id="quiz-10-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain why a class label differs from a calibrated probability. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.7.md) · [Fresh retry](practice/10.7.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)

<a id="lesson-10-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A shallow tree splits the training calls and assigns one probability per leaf. Read its held-out error against the logistic rule.

**Check your understanding.** What determines a shallow classification tree's probability for a new call?

**Try it.** An illustrative tree asks whether prior contacts are at most two. Which leaf receives a count of exactly two? What must happen first for a blank?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-7)

**You’re ready to continue when you can trace a record through the threshold rule of a decision tree** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.8 · Multi-Class and Multi-Label Strategies](../08-multi-class-and-multi-label-strategies/README.md#choose-whether-labels-can-occur-together). There you will choose an output representation when more than one label may apply.

<!-- learning-navigation: start 10.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 20 of 23 in this chapter**
> 📍 Course step 203 of 579 · Current lesson 10.7
>
> **[Next → 10.8 Choose whether labels can occur together](../08-multi-class-and-multi-label-strategies/README.md#choose-whether-labels-can-occur-together)**
>
> [← Previous · 10.6 Fit a margin on a scaled feature](../06-support-vector-machines-svm/README.md#fit-a-margin-on-a-scaled-feature)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-7)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/07-decision-trees/figures/10.7.png)

<!-- learning-navigation: end 10.7 bottom -->
