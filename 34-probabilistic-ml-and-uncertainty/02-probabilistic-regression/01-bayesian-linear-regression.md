<!-- node-id: 34.2.1; role: section -->
# Bayesian Linear Regression

**By the end of this unit, you can identify two sources of uncertainty in a Bayesian regression prediction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → [34.2 Probabilistic Regression](README.md#probabilistic-regression) → 34.2.1 Bayesian Linear Regression

**Build on the parent lesson.** [34.2 · Probabilistic Regression](README.md#probabilistic-regression) introduces how to describe what a predictive distribution adds to a mean prediction.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Bayesian Linear Regression](#lesson-34-2-1-part-1) · [2. Work it out · Identify two sources of uncertainty in a Bayesian regression prediction](#lesson-34-2-1-part-2) · [3. Model and app · What distinguishes a Bayesian posterior from the customer bootstrap used here?](#lesson-34-2-1-part-3) · [Practice and answers](#lesson-34-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 5 of 13 in this chapter**
> 📍 Course step 521 of 579 · Current lesson 34.2.1
>
> **[Next → 34.2.2 Gaussian Process Regression](02-gaussian-process-regression.md#gaussian-process-regression)**
>
> [← Previous · 34.2 Probabilistic Regression](README.md#probabilistic-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-2-1)

<!-- learning-navigation: end 34.2.1 top -->

</details>

<a id="lesson-34-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 34.2.1 / Steps 1–3 · Bayesian Linear Regression</strong></p>

<a id="lesson-34-2-1-step-1"></a>

## 1. Introduction: build intuition

Even if a fitted line were known exactly, new durations can vary around it. How does one observation update a slope?

A Bayesian posterior changes prior beliefs using a likelihood.

<a id="lesson-34-2-1-step-2"></a>

## 2. What it is and why it matters

Take a zero-intercept line at x=1. The slope prior is normal with mean zero and variance one. Measurement noise is normal with variance one. One observation gives posterior precision two and posterior mean equal to half the measured y. For a new observation at x=2, parameter variance contributes four times the posterior slope variance.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Use Bayesian regression when uncertainty about fitted coefficients or prior knowledge matters.

<a id="lesson-34-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 34.2.1 / Steps 4–5 · Work it out · Identify two sources of uncertainty in a Bayesian regression prediction</strong></p>

<a id="lesson-34-2-1-step-4"></a>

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

![y = 4 gives mean slope 2.0 predictive variance at 2 3.0.](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-1.png)

Follow the input into the calculation. Increasing information about the slope reduces parameter uncertainty. Noise in a new observation remains.

<a id="lesson-34-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Even if a fitted line were known exactly, new durations can vary around it. Use this case to identify two sources of uncertainty in a Bayesian regression prediction.

**Worked reasoning.** Uncertainty about the line itself adds a second source of variation.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 34.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>y</code> | <code>4</code> |
| Terminal · final line | <code>mean slope 2.0 predictive variance at 2 3.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/examples/34-2-1.py`. [Open the script](examples/34-2-1.py).

```python
y = 4
print('mean slope',y/2,'predictive variance at 2',1+4*0.5)
```

Expected output

```text
mean slope 2.0 predictive variance at 2 3.0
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

<a id="lesson-34-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 34.2.1 / Steps 6–7 · Model and app · What distinguishes a Bayesian posterior from the customer bootstrap used here?</strong></p>

<a id="lesson-34-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

A Bayesian posterior changes prior beliefs using a likelihood. The customer bootstrap in this project uses resampling without specifying such a prior.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The customer bootstrap in this project uses resampling without specifying such a prior.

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

<a id="quiz-34-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `y` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-2-1.md) · [Fresh retry](practice/34-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-34-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A Bayesian posterior changes prior beliefs using a likelihood. The customer bootstrap in this project uses resampling without specifying such a prior.

**Check your understanding.** What distinguishes a Bayesian posterior from the customer bootstrap used here?

**Try it.** In a Bayesian linear duration model, why can predictions remain uncertain even if the coefficient values were known?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-2-1)

**You’re ready to continue when you can identify two sources of uncertainty in a Bayesian regression prediction** on the closing exercise and explain how you checked your answer.

**Next unit.** [34.2.2 · Gaussian Process Regression](02-gaussian-process-regression.md#gaussian-process-regression). There you will explain how a kernel controls which inputs inform each other in Gaussian-process regression.

<!-- learning-navigation: start 34.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 5 of 13 in this chapter**
> 📍 Course step 521 of 579 · Current lesson 34.2.1
>
> **[Next → 34.2.2 Gaussian Process Regression](02-gaussian-process-regression.md#gaussian-process-regression)**
>
> [← Previous · 34.2 Probabilistic Regression](README.md#probabilistic-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-2-1)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-1.png)

<!-- learning-navigation: end 34.2.1 bottom -->
