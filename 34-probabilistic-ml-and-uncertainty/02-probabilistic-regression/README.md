<!-- node-id: 34.2; role: topic -->
# Probabilistic Regression

**By the end of this unit, you can describe what a predictive distribution adds to a mean prediction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → 34.2 Probabilistic Regression

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 34.2.1 | Section | [Bayesian Linear Regression](01-bayesian-linear-regression.md#bayesian-linear-regression) |
| 34.2.2 | Section | [Gaussian Process Regression](02-gaussian-process-regression.md#gaussian-process-regression) |
| 34.2.3 | Section | [Share Information Across Groups With Partial Pooling](03-share-information-across-groups-with-partial-pooling.md#share-information-across-groups-with-partial-pooling) |

**Build on the parent lesson.** [34 · Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) introduces how to distinguish a probability for one outcome from a measure of uncertainty about a model.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Probabilistic Regression](#lesson-34-2-part-1) · [2. Work it out · Describe what a predictive distribution adds to a mean prediction](#lesson-34-2-part-2) · [3. Model and app · What extra assumptions belong to a probabilistic numerical target?](#lesson-34-2-part-3) · [Practice and answers](#lesson-34-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 4 of 13 in this chapter**
> 📍 Course step 520 of 579 · Current lesson 34.2
>
> **[Next → 34.2.1 Bayesian Linear Regression](01-bayesian-linear-regression.md#bayesian-linear-regression)**
>
> [← Previous · 34.1.1 Distinguish Probability, Intervals and Abstention](../01-uncertainty-and-decisions/01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-2)

<!-- learning-navigation: end 34.2 top -->

</details>

<a id="lesson-34-2-part-1"></a>

<p class="lesson-band"><strong>Topic 34.2 / Steps 1–3 · Probabilistic Regression</strong></p>

<a id="lesson-34-2-step-1"></a>

## 1. Introduction: build intuition

Two duration models both give a mean of ten minutes. Why add noise when predicting a future measurement?

A distribution for a continuous amount needs units and assumptions about noise.

<a id="lesson-34-2-step-2"></a>

## 2. What it is and why it matters

If a fitted mean has variance one and independent new measurement noise has variance four, predictive variance is five. The posterior mean alone hides both components. The decomposition depends on the assumed observation model.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Predict a distribution when spread, quantiles or extreme outcomes affect the decision.

<a id="lesson-34-2-part-2"></a>

<p class="lesson-band"><strong>Topic 34.2 / Steps 4–5 · Work it out · Describe what a predictive distribution adds to a mean prediction</strong></p>

<a id="lesson-34-2-step-4"></a>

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

![noise_var = 4 gives 5.](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2.png)

Follow the input into the calculation. Variances add under independence. Standard deviations would combine by taking the square root after adding variances.

<a id="lesson-34-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two duration models both give a mean of ten minutes. Use this case to describe what a predictive distribution adds to a mean prediction.

**Worked reasoning.** One expects values near ten and the other expects a wide spread. A prediction distribution can distinguish them.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 34.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>noise_var</code> | <code>4</code> |
| Terminal · final line | <code>5</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/examples/34-2.py`. [Open the script](examples/34-2.py).

```python
noise_var = 4
print(1+noise_var)
```

Expected output

```text
5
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

<a id="lesson-34-2-part-3"></a>

<p class="lesson-band"><strong>Topic 34.2 / Steps 6–7 · Model and app · What extra assumptions belong to a probabilistic numerical target?</strong></p>

<a id="lesson-34-2-step-6"></a>

## 6. Show how to apply the concept to a model

A distribution for a continuous amount needs units and assumptions about noise. The call predictor instead estimates a binary event probability.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The call predictor instead estimates a binary event probability.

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

<a id="quiz-34-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `noise_var` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-2.md) · [Fresh retry](practice/34-2.md). Move on when you can justify your output on a new case.

- [34.2.1 Bayesian Linear Regression](01-bayesian-linear-regression.md)
- [34.2.2 Gaussian Process Regression](02-gaussian-process-regression.md)
- [34.2.3 Share Information Across Groups With Partial Pooling](03-share-information-across-groups-with-partial-pooling.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-34-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A distribution for a continuous amount needs units and assumptions about noise. The call predictor instead estimates a binary event probability.

**Check your understanding.** What extra assumptions belong to a probabilistic numerical target?

**Try it.** Two duration models predict the same mean. What can a predictive distribution tell a caller that the mean alone cannot?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-2)

**You’re ready to continue when you can describe what a predictive distribution adds to a mean prediction** on the closing exercise and explain how you checked your answer.

**Next unit.** [34.2.1 · Bayesian Linear Regression](01-bayesian-linear-regression.md#bayesian-linear-regression). There you will identify two sources of uncertainty in a Bayesian regression prediction.

<!-- learning-navigation: start 34.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 4 of 13 in this chapter**
> 📍 Course step 520 of 579 · Current lesson 34.2
>
> **[Next → 34.2.1 Bayesian Linear Regression](01-bayesian-linear-regression.md#bayesian-linear-regression)**
>
> [← Previous · 34.1.1 Distinguish Probability, Intervals and Abstention](../01-uncertainty-and-decisions/01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-2)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2.png)

<!-- learning-navigation: end 34.2 bottom -->
