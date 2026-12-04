<!-- node-id: 9.3.3; role: section -->
# Keep candidate selection inside nested validation

**By the end of this unit, you can keep an outer validation group independent of inner model selection.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → [9.3 Cross-Validation](README.md#rotate-development-folds-while-preserving-the-contract) → 9.3.3 Nested Cross-Validation

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9.3 · Cross-Validation](README.md#rotate-development-folds-while-preserving-the-contract) introduces how to trace which customers are fitted and which are held out in one validation round.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Keep candidate selection inside nested validation](#lesson-9-3-3-part-1) · [2. Work it out · Keep an outer validation group independent of inner model selection](#lesson-9-3-3-part-2) · [3. Model and app · Is the lowest of the nine displayed development scores an unbiased final score for the selected method?](#lesson-9-3-3-part-3) · [Practice and answers](#lesson-9-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 9 of 17 in this chapter**
> 📍 Course step 175 of 579 · Current lesson 9.3.3
>
> **[Next → 9.3.4 Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim)**
>
> [← Previous · 9.3.2 Respect group and time structure](02-respect-group-and-time-structure.md#respect-group-and-time-structure)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3-3)

<!-- learning-navigation: end 9.3.3 top -->

</details>

<a id="lesson-9-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 9.3.3 / Steps 1–3 · Keep candidate selection inside nested validation</strong></p>

<a id="lesson-9-3-3-step-1"></a>

## 1. Introduction: build intuition

Put one group of customers in a sealed envelope. Can you use the same validation score to pick and judge a setting?

Nested validation separates choosing a candidate from estimating the quality of that choice.

<a id="lesson-9-3-3-step-2"></a>

## 2. What it is and why it matters

Trying many candidates and reporting the best score favors lucky candidates. In nested cross-validation each outer training set runs its own inner search. The chosen candidate is then evaluated on the outer validation set that the inner loop never saw.

The outer scores estimate the whole selection procedure at that training size, not one globally fixed set of parameters. A final model can be refit on all permitted development data using a declared selection and calibration recipe. Keep any final holdout outside both loops. The tiny index example makes the isolation visible before using a larger learner.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Use an inner loop for tuning when an outer loop is intended to estimate selection-procedure performance.

<a id="lesson-9-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 9.3.3 / Steps 4–5 · Work it out · Keep an outer validation group independent of inner model selection</strong></p>

<a id="lesson-9-3-3-step-4"></a>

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

![Outer holdout untouched. Inner train/validation search. Choose candidate in inner loop. Judge on outer holdout.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Put one group of customers in a sealed envelope. Use this case to keep an outer validation group independent of inner model selection.

**Worked reasoning.** Select the penalty using only customers outside the envelope. Open it after the selection decision.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>ids</code> | <code>[0, 1, 2, 3, 4, 5, 6, 7]</code> |
| Terminal · final line | <code>inner [0, 1] [2, 3]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.3.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.3.py`.

```python
from sklearn.model_selection import KFold
ids = list(range(8))
for outer_train, outer_valid in KFold(n_splits=2).split(ids):
    print("outer", outer_valid.tolist())
    for inner_train, inner_valid in KFold(n_splits=2).split(outer_train):
        actual_train = outer_train[inner_train]
        actual_valid = outer_train[inner_valid]
        assert set(actual_train).isdisjoint(outer_valid)
        assert set(actual_valid).isdisjoint(outer_valid)
        print("inner", actual_train.tolist(), actual_valid.tolist())
```

Expected output

```text
outer [0, 1, 2, 3]
inner [6, 7] [4, 5]
inner [4, 5] [6, 7]
outer [4, 5, 6, 7]
inner [2, 3] [0, 1]
inner [0, 1] [2, 3]
```

**Read the result.** For the first outer holdout, IDs 0 through 3 are set aside. The inner comparisons use only 4 through 7. A candidate chosen on those inner comparisons can then be scored on the untouched outer rows.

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

<a id="lesson-9-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 9.3.3 / Steps 6–7 · Model and app · Is the lowest of the nine displayed development scores an unbiased final score for the selected method?</strong></p>

<a id="lesson-9-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

Selection favors favorable variation. Use an outer evaluation or a separately reserved later test.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Nested validation separates choosing a candidate from estimating the quality of that choice.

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

<a id="quiz-9-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> With three candidate settings, two inner folds and two outer folds, count inner fits. Explain which result chooses a candidate. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.3.md) · [Fresh retry](practice/9.3.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-9-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Nested validation separates choosing a candidate from estimating the quality of that choice.

**Check your understanding.** Is the lowest of the nine displayed development scores an unbiased final score for the selected method?

**Try it.** In nested validation, may an outer held-out customer decide which regularization strength is used?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-3-3)

**You’re ready to continue when you can keep an outer validation group independent of inner model selection** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.3.4 · Choose Grouped, Temporal or Spatial Validation](04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim). There you will match a grouped or temporal validation design to an intended deployment claim.

<!-- learning-navigation: start 9.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 9 of 17 in this chapter**
> 📍 Course step 175 of 579 · Current lesson 9.3.3
>
> **[Next → 9.3.4 Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim)**
>
> [← Previous · 9.3.2 Respect group and time structure](02-respect-group-and-time-structure.md#respect-group-and-time-structure)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3-3)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.3.png)

<!-- learning-navigation: end 9.3.3 bottom -->
