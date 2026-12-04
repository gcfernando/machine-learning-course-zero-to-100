<!-- node-id: 11.3; role: topic -->
# Boosting

**By the end of this unit, you can distinguish learning from earlier mistakes from fitting independent resamples.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [11 Ensemble Learning](../README.md#ensemble-learning) → 11.3 Boosting

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 11.3.1 | Section | [AdaBoost](01-adaboost.md#adaboost) |
| 11.3.2 | Section | [Gradient Boosting Machines (GBM)](02-gradient-boosting-machines-gbm.md#gradient-boosting-machines-gbm) |
| 11.3.3 | Section | [Modern Gradient Boosting Libraries](03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries) |

**Build on the parent lesson.** [11 · Ensemble Learning](../README.md#ensemble-learning) introduces how to combine candidate predictions under a declared weighting rule.

**Before you start.** An ensemble combines several fitted rules. A base learner is one contributing rule. [Revisit 10.7 · Decision Trees](../../10-supervised-learning/07-decision-trees/README.md#read-a-root-split-and-its-leaves).

<!-- unit-reading-map -->

**In this unit**

[1. Boosting](#lesson-11-3-part-1) · [2. Work it out · Distinguish learning from earlier mistakes from fitting independent resamples](#lesson-11-3-part-2) · [3. Model and app · How is a boosting round related to earlier mistakes?](#lesson-11-3-part-3) · [Practice and answers](#lesson-11-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 11.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 6 of 12 in this chapter**
> 📍 Course step 212 of 579 · Current lesson 11.3
>
> **[Next → 11.3.1 AdaBoost](01-adaboost.md#adaboost)**
>
> [← Previous · 11.2.2 Random Forest](../02-bagging/02-random-forest.md#random-forest)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-3)

<!-- learning-navigation: end 11.3 top -->

</details>

<a id="lesson-11-3-part-1"></a>

<p class="lesson-band"><strong>Topic 11.3 / Steps 1–3 · Boosting</strong></p>

<a id="lesson-11-3-step-1"></a>

## 1. Introduction: build intuition

Write the first model’s prediction beside its observed outcome. What does the next learner need to correct?

Boosting builds the next learner in response to mistakes made so far.

<a id="lesson-11-3-step-2"></a>

## 2. What it is and why it matters

A prediction of five minutes is short by three when the training observation is eight. Squared-error boosting fits the next learner to residuals. A shrinkage rate of one half moves only halfway along its proposed correction.

**In the shared project.** An ensemble combines multiple fitted rules. Averaging probabilities gives a combined estimate. Combining highly similar mistakes can leave much of the original error in place.

<a id="lesson-11-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use an ensemble when its members provide useful differences. Evaluate whether the improvement pays for the added computation.

Use boosting to improve a current ensemble through sequential corrections, while monitoring development error.

<a id="lesson-11-3-part-2"></a>

<p class="lesson-band"><strong>Topic 11.3 / Steps 4–5 · Work it out · Distinguish learning from earlier mistakes from fitting independent resamples</strong></p>

<a id="lesson-11-3-step-4"></a>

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

![observed = 8 gives 6.5.](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3.png)

Follow the input into the calculation. Subtract the current estimate to obtain the residual before multiplying by the learning rate.

<a id="lesson-11-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write the first model’s prediction beside its observed outcome. Use this case to distinguish learning from earlier mistakes from fitting independent resamples.

**Worked reasoning.** A boosting stage uses information from that mismatch. A bagged fit starts from its sampled training records.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 11.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>observed</code> | <code>8</code> |
| Line 2 · <code>current</code> | <code>5</code> |
| Line 3 · <code>residual</code> | <code>3</code> |
| Terminal · final line | <code>6.5</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 11-ensemble-learning/03-boosting/examples/11-3.py`. [Open the script](examples/11-3.py).

```python
observed = 8
current = 5
residual = observed-current
print(current + 0.5*residual)
```

Expected output

```text
6.5
```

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

<a id="lesson-11-3-part-3"></a>

<p class="lesson-band"><strong>Topic 11.3 / Steps 6–7 · Model and app · How is a boosting round related to earlier mistakes?</strong></p>

<a id="lesson-11-3-step-6"></a>

## 6. Show how to apply the concept to a model

Boosting builds the next learner in response to mistakes made so far. Reserve entire customers for measuring the combined rule.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-11-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Reserve entire customers for measuring the combined rule.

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

<a id="quiz-11-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `observed` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-3.md) · [Fresh retry](practice/11-3.md). Move on when you can justify your output on a new case.

- [11.3.1 AdaBoost](01-adaboost.md)
- [11.3.2 Gradient Boosting Machines (GBM)](02-gradient-boosting-machines-gbm.md)
- [11.3.3 Modern Gradient Boosting Libraries](03-modern-gradient-boosting-libraries.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-11-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Boosting builds the next learner in response to mistakes made so far. Reserve entire customers for measuring the combined rule.

**Check your understanding.** How is a boosting round related to earlier mistakes?

**Try it.** How does the information used to fit the second boosting stage differ from fitting the second bagged tree?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-11-3)

**You’re ready to continue when you can distinguish learning from earlier mistakes from fitting independent resamples** on the closing exercise and explain how you checked your answer.

**Next unit.** [11.3.1 · AdaBoost](01-adaboost.md#adaboost). There you will trace how a misclassified observation changes weight in boosting.

<!-- learning-navigation: start 11.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 6 of 12 in this chapter**
> 📍 Course step 212 of 579 · Current lesson 11.3
>
> **[Next → 11.3.1 AdaBoost](01-adaboost.md#adaboost)**
>
> [← Previous · 11.2.2 Random Forest](../02-bagging/02-random-forest.md#random-forest)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-3)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3.png)

<!-- learning-navigation: end 11.3 bottom -->
