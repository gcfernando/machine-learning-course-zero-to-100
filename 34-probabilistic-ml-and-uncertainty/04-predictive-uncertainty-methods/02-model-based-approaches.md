<!-- node-id: 34.4.2; role: section -->
# Model-Based Approaches

**By the end of this unit, you can check a model-based interval against how errors vary with the inputs.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → [34.4 Predictive Uncertainty Methods](README.md#predictive-uncertainty-methods) → 34.4.2 Model-Based Approaches

**Build on the parent lesson.** [34.4 · Predictive Uncertainty Methods](README.md#predictive-uncertainty-methods) introduces how to check what evidence supports an uncertainty estimate on an unfamiliar input.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Model-Based Approaches](#lesson-34-4-2-part-1) · [2. Work it out · Check a model-based interval against how errors vary with the inputs](#lesson-34-4-2-part-2) · [3. Model and app · Does disagreement among nine fitted models automatically define a predictive interval?](#lesson-34-4-2-part-3) · [Practice and answers](#lesson-34-4-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 12 of 13 in this chapter**
> 📍 Course step 528 of 579 · Current lesson 34.4.2
>
> **[Next → 34.4.3 Return a Set of Plausible Classes](03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes)**
>
> [← Previous · 34.4.1 Split Conformal Prediction](01-split-conformal-prediction.md#split-conformal-prediction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-4-2)

<!-- learning-navigation: end 34.4.2 top -->

</details>

<a id="lesson-34-4-2-part-1"></a>

<p class="lesson-band"><strong>Section 34.4.2 / Steps 1–3 · Model-Based Approaches</strong></p>

<a id="lesson-34-4-2-step-1"></a>

## 1. Introduction: build intuition

Place errors for low contact counts beside errors for high counts. What does model disagreement measure?

Differences between fitted models can reveal sensitivity.

<a id="lesson-34-4-2-step-2"></a>

## 2. What it is and why it matters

Three plausible fits predict a mean for the same case. Their spread measures disagreement in this ensemble. Outcome noise can remain even when every member gives the same answer. Dropout samples vary masks; a Bayesian model averages over a posterior and variational methods approximate that posterior.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-4-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Use model-based intervals only after checking residual or distributional assumptions against held-out data.

<a id="lesson-34-4-2-part-2"></a>

<p class="lesson-band"><strong>Section 34.4.2 / Steps 4–5 · Work it out · Check a model-based interval against how errors vary with the inputs</strong></p>

<a id="lesson-34-4-2-step-4"></a>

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

![members = [1, 2, 3] gives 0.667.](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-2.png)

Follow the input into the calculation. Check calibration under shift. An ensemble sharing the same blind spot can agree confidently on a poor prediction.

<a id="lesson-34-4-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Place errors for low contact counts beside errors for high counts. Use this case to check a model-based interval against how errors vary with the inputs.

**Worked reasoning.** If one group varies much more, a constant-noise assumption may give misleading interval widths.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 34.4.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>members</code> | <code>[1, 2, 3]</code> |
| Terminal · final line | <code>0.667</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/examples/34-4-2.py`. [Open the script](examples/34-4-2.py).

```python
members = [1, 2, 3]
from statistics import pvariance
print(round(pvariance(members),3))
```

Expected output

```text
0.667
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

<a id="lesson-34-4-2-part-3"></a>

<p class="lesson-band"><strong>Section 34.4.2 / Steps 6–7 · Model and app · Does disagreement among nine fitted models automatically define a predictive interval?</strong></p>

<a id="lesson-34-4-2-step-6"></a>

## 6. Show how to apply the concept to a model

Differences between fitted models can reveal sensitivity. The spread between nine candidate errors is not automatically a calibrated prediction interval.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-4-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The spread between nine candidate errors is not automatically a calibrated prediction interval.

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

<a id="quiz-34-4-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `members` to `[2, 2, 2]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-4-2.md) · [Fresh retry](practice/34-4-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-34-4-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Differences between fitted models can reveal sensitivity. The spread between nine candidate errors is not automatically a calibrated prediction interval.

**Check your understanding.** Does disagreement among nine fitted models automatically define a predictive interval?

**Try it.** A model-based interval assumes constant noise across contact counts. What diagnostic could reveal a problem?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-4-2)

**You’re ready to continue when you can check a model-based interval against how errors vary with the inputs** on the closing exercise and explain how you checked your answer.

**Next unit.** [34.4.3 · Return a Set of Plausible Classes](03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes). There you will explain a set-valued prediction to the client.

<!-- learning-navigation: start 34.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 12 of 13 in this chapter**
> 📍 Course step 528 of 579 · Current lesson 34.4.2
>
> **[Next → 34.4.3 Return a Set of Plausible Classes](03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes)**
>
> [← Previous · 34.4.1 Split Conformal Prediction](01-split-conformal-prediction.md#split-conformal-prediction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-4-2)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-2.png)

<!-- learning-navigation: end 34.4.2 bottom -->
