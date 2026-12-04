<!-- node-id: 15.6.3; role: section -->
# Information Criteria (Statistical Models)

**By the end of this unit, you can identify the fit and complexity information needed for an information criterion.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.6 Model Selection and Comparison](README.md#model-selection-and-comparison) → 15.6.3 Information Criteria (Statistical Models)

**Build on the parent lesson.** [15.6 · Model Selection and Comparison](README.md#model-selection-and-comparison) introduces how to declare an evaluation rule for choosing between competing models.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Information Criteria (Statistical Models)](#lesson-15-6-3-part-1) · [2. Work it out · Identify the fit and complexity information needed for an information criterion](#lesson-15-6-3-part-2) · [3. Model and app · Can you derive an information criterion from a list of Brier scores alone?](#lesson-15-6-3-part-3) · [Practice and answers](#lesson-15-6-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.6.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 18 of 22 in this chapter**
> 📍 Course step 293 of 579 · Current lesson 15.6.3
>
> **[Next → 15.6.4 Compare Paired Results and Practical Effects](04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects)**
>
> [← Previous · 15.6.2 Statistical Comparison](02-statistical-comparison.md#statistical-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-6-3)

<!-- learning-navigation: end 15.6.3 top -->

</details>

<a id="lesson-15-6-3-part-1"></a>

<p class="lesson-band"><strong>Section 15.6.3 / Steps 1–3 · Information Criteria (Statistical Models)</strong></p>

<a id="lesson-15-6-3-step-1"></a>

## 1. Introduction: build intuition

Two models classify the same calls correctly but assign different probabilities and have different numbers of parameters. Does a better fit justify more parameters?

Comparing information criteria requires a compatible likelihood and parameter count.

<a id="lesson-15-6-3-step-2"></a>

## 2. What it is and why it matters

For models fitted to the same observations under comparable likelihoods, AIC equals twice the parameter count minus twice the maximized log likelihood. With log likelihood −10 and two parameters it is 24. A smaller value is favored within the comparison.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-6-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Use likelihood-based criteria only for models and datasets for which the likelihood comparison is meaningful.

<a id="lesson-15-6-3-part-2"></a>

<p class="lesson-band"><strong>Section 15.6.3 / Steps 4–5 · Work it out · Identify the fit and complexity information needed for an information criterion</strong></p>

<a id="lesson-15-6-3-step-4"></a>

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

![parameters = 2 gives 24.](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-3.png)

Follow the input into the calculation. At equal likelihood extra parameters add penalty. BIC uses log of the sample size in place of two for its penalty factor.

<a id="lesson-15-6-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two models classify the same calls correctly but assign different probabilities and have different numbers of parameters. Use this case to identify the fit and complexity information needed for an information criterion.

**Worked reasoning.** A count of correct actions alone cannot distinguish their likelihoods or complexity penalties.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.6.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>parameters</code> | <code>2</code> |
| Line 2 · <code>log_likelihood</code> | <code>-10</code> |
| Terminal · final line | <code>24</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/examples/15-6-3.py`. [Open the script](examples/15-6-3.py).

```python
parameters = 2
log_likelihood=-10
print(2*parameters-2*log_likelihood)
```

Expected output

```text
24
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

<a id="lesson-15-6-3-part-3"></a>

<p class="lesson-band"><strong>Section 15.6.3 / Steps 6–7 · Model and app · Can you derive an information criterion from a list of Brier scores alone?</strong></p>

<a id="lesson-15-6-3-step-6"></a>

## 6. Show how to apply the concept to a model

Comparing information criteria requires a compatible likelihood and parameter count. The available Brier ranking answers another question.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-6-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

The available Brier ranking answers another question.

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

<a id="quiz-15-6-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `parameters` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-6-3.md) · [Fresh retry](practice/15-6-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-6-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Comparing information criteria requires a compatible likelihood and parameter count. The available Brier ranking answers another question.

**Check your understanding.** Can you derive an information criterion from a list of Brier scores alone?

**Try it.** What information does an information criterion need beyond a fitted model’s classification accuracy?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-6-3)

**You’re ready to continue when you can identify the fit and complexity information needed for an information criterion** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.6.4 · Compare Paired Results and Practical Effects](04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects). There you will calculate a paired loss difference and interpret its sign.

<!-- learning-navigation: start 15.6.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 18 of 22 in this chapter**
> 📍 Course step 293 of 579 · Current lesson 15.6.3
>
> **[Next → 15.6.4 Compare Paired Results and Practical Effects](04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects)**
>
> [← Previous · 15.6.2 Statistical Comparison](02-statistical-comparison.md#statistical-comparison)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-6-3)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-3.png)

<!-- learning-navigation: end 15.6.3 bottom -->
