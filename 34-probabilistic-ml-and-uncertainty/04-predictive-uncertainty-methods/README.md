<!-- node-id: 34.4; role: topic -->
# Predictive Uncertainty Methods

**By the end of this unit, you can check what evidence supports an uncertainty estimate on an unfamiliar input.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → 34.4 Predictive Uncertainty Methods

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 34.4.1 | Section | [Split Conformal Prediction](01-split-conformal-prediction.md#split-conformal-prediction) |
| 34.4.2 | Section | [Model-Based Approaches](02-model-based-approaches.md#model-based-approaches) |
| 34.4.3 | Section | [Return a Set of Plausible Classes](03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes) |

**Build on the parent lesson.** [34 · Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) introduces how to distinguish a probability for one outcome from a measure of uncertainty about a model.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Predictive Uncertainty Methods](#lesson-34-4-part-1) · [2. Work it out · Check what evidence supports an uncertainty estimate on an unfamiliar input](#lesson-34-4-part-2) · [3. Model and app · Which quantity is uncertain in the resampling experiment?](#lesson-34-4-part-3) · [Practice and answers](#lesson-34-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 10 of 13 in this chapter**
> 📍 Course step 526 of 579 · Current lesson 34.4
>
> **[Next → 34.4.1 Split Conformal Prediction](01-split-conformal-prediction.md#split-conformal-prediction)**
>
> [← Previous · 34.3.1 Factorization and Inference](../03-probabilistic-graphical-models/01-factorization-and-inference.md#factorization-and-inference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-4)

<!-- learning-navigation: end 34.4 top -->

</details>

<a id="lesson-34-4-part-1"></a>

<p class="lesson-band"><strong>Topic 34.4 / Steps 1–3 · Predictive Uncertainty Methods</strong></p>

<a id="lesson-34-4-step-1"></a>

## 1. Introduction: build intuition

Several models can agree because they share the same training gaps. How wide is a residual-based prediction interval?

A method that quantifies uncertainty needs its target stated explicitly.

<a id="lesson-34-4-step-2"></a>

## 2. What it is and why it matters

A frozen model predicts ten minutes. On independent calibration rows choose a suitable absolute-error cutoff q. Report [10-q,10+q] and its width. Test exchangeability before applying a calibration result to a shifted population.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Evaluate uncertainty estimates on representative held-out observations before presenting them as reliable.

<a id="lesson-34-4-part-2"></a>

<p class="lesson-band"><strong>Topic 34.4 / Steps 4–5 · Work it out · Check what evidence supports an uncertainty estimate on an unfamiliar input</strong></p>

<a id="lesson-34-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

**Miniature example.**

![q = 2 gives 8 12 4.](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4.png)

Follow the input into the calculation. Two intervals with the same empirical coverage can impose different costs if one is much wider.

<a id="lesson-34-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Several models can agree because they share the same training gaps. Use this case to check what evidence supports an uncertainty estimate on an unfamiliar input.

**Worked reasoning.** Inspect coverage on relevant held-out cases before treating their agreement as evidence of low error.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 34.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>q</code> | <code>2</code> |
| Terminal · final line | <code>8 12 4</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/examples/34-4.py`. [Open the script](examples/34-4.py).

```python
q = 2
print(10-q,10+q,2*q)
```

Expected output

```text
8 12 4
```

<details markdown="1"><summary>Shared project comparison · uncertainty</summary>

**Hand check on the call records.** Draw 48 training customers with replacement, including both calls whenever a customer is picked. A draw still contains 96 events. Repeat 1,000 times with seed 42 and take the middle 95% of the resulting rates; the endpoints round to 0.2289 and 0.3646.

From the course folder run `python projects/pre-call/course_cases.py uncertainty`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (uncertainty)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    sample = run(["uncertainty"])["uncertainty"]
    print(sample["customers"], sample["resamples"], sample["percentile_interval"])

</details>

<a id="lesson-34-4-part-3"></a>

<p class="lesson-band"><strong>Topic 34.4 / Steps 6–7 · Model and app · Which quantity is uncertain in the resampling experiment?</strong></p>

<a id="lesson-34-4-step-6"></a>

## 6. Show how to apply the concept to a model

A method that quantifies uncertainty needs its target stated explicitly. A group-rate interval is different from a predictive set.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

A group-rate interval is different from a predictive set.

The displayed number is a single calibrated estimate. The separate resampling interval measures uncertainty about a group rate and has no field in this response.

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

<a id="quiz-34-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `q` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-4.md) · [Fresh retry](practice/34-4.md). Move on when you can justify your output on a new case.

- [34.4.1 Split Conformal Prediction](01-split-conformal-prediction.md)
- [34.4.2 Model-Based Approaches](02-model-based-approaches.md)
- [34.4.3 Return a Set of Plausible Classes](03-return-a-set-of-plausible-classes.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-34-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A method that quantifies uncertainty needs its target stated explicitly. A group-rate interval is different from a predictive set.

**Check your understanding.** Which quantity is uncertain in the resampling experiment?

**Try it.** Three models agree on a request unlike every training example. Does agreement establish low real-world error?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-4)

**You’re ready to continue when you can check what evidence supports an uncertainty estimate on an unfamiliar input** on the closing exercise and explain how you checked your answer.

**Next unit.** [34.4.1 · Split Conformal Prediction](01-split-conformal-prediction.md#split-conformal-prediction). There you will reserve a separate calibration set for a split-conformal interval.

<!-- learning-navigation: start 34.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 10 of 13 in this chapter**
> 📍 Course step 526 of 579 · Current lesson 34.4
>
> **[Next → 34.4.1 Split Conformal Prediction](01-split-conformal-prediction.md#split-conformal-prediction)**
>
> [← Previous · 34.3.1 Factorization and Inference](../03-probabilistic-graphical-models/01-factorization-and-inference.md#factorization-and-inference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-4)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4.png)

<!-- learning-navigation: end 34.4 bottom -->
