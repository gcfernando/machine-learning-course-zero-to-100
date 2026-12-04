<!-- node-id: 11.3.2; role: section -->
# Gradient Boosting Machines (GBM)

**By the end of this unit, you can compute a residual that a new boosting stage should correct.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [11 Ensemble Learning](../README.md#ensemble-learning) → [11.3 Boosting](README.md#boosting) → 11.3.2 Gradient Boosting Machines (GBM)

**Build on the parent lesson.** [11.3 · Boosting](README.md#boosting) introduces how to distinguish learning from earlier mistakes from fitting independent resamples.

**Before you start.** An ensemble combines several fitted rules. A base learner is one contributing rule. [Revisit 10.7 · Decision Trees](../../10-supervised-learning/07-decision-trees/README.md#read-a-root-split-and-its-leaves).

<!-- unit-reading-map -->

**In this unit**

[1. Gradient Boosting Machines (GBM)](#lesson-11-3-2-part-1) · [2. Work it out · Compute a residual that a new boosting stage should correct](#lesson-11-3-2-part-2) · [3. Model and app · What is a small boosting correction trying to change?](#lesson-11-3-2-part-3) · [Practice and answers](#lesson-11-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 11.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 8 of 12 in this chapter**
> 📍 Course step 214 of 579 · Current lesson 11.3.2
>
> **[Next → 11.3.3 Modern Gradient Boosting Libraries](03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries)**
>
> [← Previous · 11.3.1 AdaBoost](01-adaboost.md#adaboost)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-3-2)

<!-- learning-navigation: end 11.3.2 top -->

</details>

<a id="lesson-11-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 11.3.2 / Steps 1–3 · Gradient Boosting Machines (GBM)</strong></p>

<a id="lesson-11-3-2-step-1"></a>

## 1. Introduction: build intuition

A current prediction of 0.4 falls short of a target of 1. What correction belongs in a tree leaf?

Repeated small corrections can reduce an objective.

<a id="lesson-11-3-2-step-2"></a>

## 2. What it is and why it matters

Two training residuals in one leaf are two and six. For squared error, the constant minimizing squared residual error is their mean. Add one quarter of this proposal to the current prediction of five.

**In the shared project.** An ensemble combines multiple fitted rules. Averaging probabilities gives a combined estimate. Combining highly similar mistakes can leave much of the original error in place.

<a id="lesson-11-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use an ensemble when its members provide useful differences. Evaluate whether the improvement pays for the added computation.

Use gradient boosting when a differentiable objective supplies informative updates for successive learners.

<a id="lesson-11-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 11.3.2 / Steps 4–5 · Work it out · Compute a residual that a new boosting stage should correct</strong></p>

<a id="lesson-11-3-2-step-4"></a>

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

![residuals = [2, 6] gives 6.0.](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3-2.png)

Follow the input into the calculation. Only rows in this training leaf contribute to its correction.

<a id="lesson-11-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A current prediction of 0.4 falls short of a target of 1. Use this case to compute a residual that a new boosting stage should correct.

**Worked reasoning.** Subtract 0.4 from 1 to get a positive correction of 0.6 under squared error.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 11.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>residuals</code> | <code>[2, 6]</code> |
| Terminal · final line | <code>6.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 11-ensemble-learning/03-boosting/examples/11-3-2.py`. [Open the script](examples/11-3-2.py).

```python
residuals = [2, 6]
from statistics import mean
print(5 + .25*mean(residuals))
```

Expected output

```text
6.0
```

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

<a id="lesson-11-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 11.3.2 / Steps 6–7 · Model and app · What is a small boosting correction trying to change?</strong></p>

<a id="lesson-11-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

Repeated small corrections can reduce an objective. Inspect one correction manually before comparing a boosted model with a single tree.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-11-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Inspect one correction manually before comparing a boosted model with a single tree.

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

<a id="quiz-11-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `residuals` to `[-2, 2]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-3-2.md) · [Fresh retry](practice/11-3-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-11-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Repeated small corrections can reduce an objective. Inspect one correction manually before comparing a boosted model with a single tree.

**Check your understanding.** What is a small boosting correction trying to change?

**Try it.** For a squared-error miniature, a current prediction is 0.2 and the observed value is 1. What residual should the next stage try to explain?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-11-3-2)

**You’re ready to continue when you can compute a residual that a new boosting stage should correct** on the closing exercise and explain how you checked your answer.

**Next unit.** [11.3.3 · Modern Gradient Boosting Libraries](03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries). There you will make a fair comparison between boosting implementations.

<!-- learning-navigation: start 11.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 8 of 12 in this chapter**
> 📍 Course step 214 of 579 · Current lesson 11.3.2
>
> **[Next → 11.3.3 Modern Gradient Boosting Libraries](03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries)**
>
> [← Previous · 11.3.1 AdaBoost](01-adaboost.md#adaboost)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-3-2)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3-2.png)

<!-- learning-navigation: end 11.3.2 bottom -->
