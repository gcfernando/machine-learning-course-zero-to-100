<!-- node-id: 11.1; role: topic -->
# Ensemble Principles

**By the end of this unit, you can combine votes and state what a majority hides.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [11 Ensemble Learning](../README.md#ensemble-learning) → 11.1 Ensemble Principles

**Build on the parent lesson.** [11 · Ensemble Learning](../README.md#ensemble-learning) introduces how to combine candidate predictions under a declared weighting rule.

**Before you start.** An ensemble combines several fitted rules. A base learner is one contributing rule. [Revisit 10.7 · Decision Trees](../../10-supervised-learning/07-decision-trees/README.md#read-a-root-split-and-its-leaves).

<!-- unit-reading-map -->

**In this unit**

[1. Ensemble Principles](#lesson-11-1-part-1) · [2. Work it out · Combine votes and state what a majority hides](#lesson-11-1-part-2) · [3. Model and app · When does averaging two identical predictions fail to improve them?](#lesson-11-1-part-3) · [Practice and answers](#lesson-11-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 11.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 2 of 12 in this chapter**
> 📍 Course step 208 of 579 · Current lesson 11.1
>
> **[Next → 11.2 Bagging](../02-bagging/README.md#bagging)**
>
> [← Previous · 11 Ensemble Learning](../README.md#ensemble-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-1)

<!-- learning-navigation: end 11.1 top -->

</details>

<a id="lesson-11-1-part-1"></a>

<p class="lesson-band"><strong>Topic 11.1 / Steps 1–3 · Ensemble Principles</strong></p>

<a id="lesson-11-1-step-1"></a>

## 1. Introduction: build intuition

Votes yes, yes, no select yes. When do three votes help?

Two models that always make the same error gain nothing by averaging.

<a id="lesson-11-1-step-2"></a>

## 2. What it is and why it matters

Three classifiers cast binary votes. With two yes votes, majority rule predicts yes. Diversity matters: copying one defective classifier three times preserves its mistakes.

**In the shared project.** An ensemble combines multiple fitted rules. Averaging probabilities gives a combined estimate. Combining highly similar mistakes can leave much of the original error in place.

<a id="lesson-11-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use an ensemble when its members provide useful differences. Evaluate whether the improvement pays for the added computation.

Use voting for class decisions or averaging for comparable numerical predictions. Inspect disagreement among members.

<a id="lesson-11-1-part-2"></a>

<p class="lesson-band"><strong>Topic 11.1 / Steps 4–5 · Work it out · Combine votes and state what a majority hides</strong></p>

<a id="lesson-11-1-step-4"></a>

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

![votes = [1, 0, 1] gives 1.](../../assets/figures/11-ensemble-learning/01-ensemble-principles/figures/11-1.png)

Follow the input into the calculation. Count one vote per classifier. An odd panel avoids a voting tie.

<a id="lesson-11-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Votes yes, yes, no select yes. Use this case to combine votes and state what a majority hides.

**Worked reasoning.** A majority tells you which side won, yet says nothing about whether the individual scores were near or far from their thresholds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 11.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>votes</code> | <code>[1, 0, 1]</code> |
| Terminal · final line | <code>1</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 11-ensemble-learning/01-ensemble-principles/examples/11-1.py`. [Open the script](examples/11-1.py).

```python
votes = [1, 0, 1]
print(int(sum(votes)>len(votes)/2))
```

Expected output

```text
1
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

<a id="lesson-11-1-part-3"></a>

<p class="lesson-band"><strong>Topic 11.1 / Steps 6–7 · Model and app · When does averaging two identical predictions fail to improve them?</strong></p>

<a id="lesson-11-1-step-6"></a>

## 6. Show how to apply the concept to a model

If the two predictions on a call are both 0.3, their average is (0.3 + 0.3)/2 = 0.3. Averaging cannot reduce that call’s error when it leaves the prediction identical.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-11-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Compare the soft vote with its component rules.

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

<a id="quiz-11-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `votes` to `[0, 0, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-1.md) · [Fresh retry](practice/11-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-11-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Two models that always make the same error gain nothing by averaging. Compare the soft vote with its component rules.

**Check your understanding.** When does averaging two identical predictions fail to improve them?

**Try it.** Three call classifiers vote contact, skip, contact. What does majority voting retain and what information does it lose?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-11-1)

**You’re ready to continue when you can combine votes and state what a majority hides** on the closing exercise and explain how you checked your answer.

**Next unit.** [11.2 · Bagging](../02-bagging/README.md#bagging). There you will sample related observations together when building a bagged ensemble.

<!-- learning-navigation: start 11.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 2 of 12 in this chapter**
> 📍 Course step 208 of 579 · Current lesson 11.1
>
> **[Next → 11.2 Bagging](../02-bagging/README.md#bagging)**
>
> [← Previous · 11 Ensemble Learning](../README.md#ensemble-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-1)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/01-ensemble-principles/figures/11-1.png)

<!-- learning-navigation: end 11.1 bottom -->
