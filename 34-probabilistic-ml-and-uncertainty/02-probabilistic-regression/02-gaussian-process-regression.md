<!-- node-id: 34.2.2; role: section -->
# Gaussian Process Regression

**By the end of this unit, you can explain how a kernel controls which inputs inform each other in Gaussian-process regression.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → [34.2 Probabilistic Regression](README.md#probabilistic-regression) → 34.2.2 Gaussian Process Regression

**Build on the parent lesson.** [34.2 · Probabilistic Regression](README.md#probabilistic-regression) introduces how to describe what a predictive distribution adds to a mean prediction.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Gaussian Process Regression](#lesson-34-2-2-part-1) · [2. Work it out · Explain how a kernel controls which inputs inform each other in Gaussian-process regression](#lesson-34-2-2-part-2) · [3. Model and app · How can contact-count scaling affect a Gaussian process?](#lesson-34-2-2-part-3) · [Practice and answers](#lesson-34-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 6 of 13 in this chapter**
> 📍 Course step 522 of 579 · Current lesson 34.2.2
>
> **[Next → 34.2.3 Share Information Across Groups With Partial Pooling](03-share-information-across-groups-with-partial-pooling.md#share-information-across-groups-with-partial-pooling)**
>
> [← Previous · 34.2.1 Bayesian Linear Regression](01-bayesian-linear-regression.md#bayesian-linear-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-2-2)

<!-- learning-navigation: end 34.2.2 top -->

</details>

<a id="lesson-34-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 34.2.2 / Steps 1–3 · Gaussian Process Regression</strong></p>

<a id="lesson-34-2-2-step-1"></a>

## 1. Introduction: build intuition

Imagine observations at two nearby counts. How strongly do two input locations share information?

A Gaussian process relies on a notion of closeness defined by its kernel.

<a id="lesson-34-2-2-step-2"></a>

## 2. What it is and why it matters

A unit-variance radial basis function kernel has covariance exp(-distance²/2) for length scale one. Two points at distance zero therefore have covariance one. The two-point prior covariance matrix has diagonal ones and the calculated off-diagonal entries. Add measurement noise to the diagonal for fitting.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Consider Gaussian processes when a defensible kernel describes similarity and computational cost is manageable.

<a id="lesson-34-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 34.2.2 / Steps 4–5 · Work it out · Explain how a kernel controls which inputs inform each other in Gaussian-process regression</strong></p>

<a id="lesson-34-2-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![distance = 1 gives 0.607.](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-2.png)

Follow the input into the calculation. A longer length scale strengthens distant correlations. Extrapolation beyond observations depends on the prior mean and kernel.

<a id="lesson-34-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Imagine observations at two nearby counts. Use this case to explain how a kernel controls which inputs inform each other in Gaussian-process regression.

**Worked reasoning.** A kernel that treats them as strongly related lets evidence at one inform the other. The chosen relationship is a modeling assumption.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 34.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>distance</code> | <code>1</code> |
| Terminal · final line | <code>0.607</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/examples/34-2-2.py`. [Open the script](examples/34-2-2.py).

```python
distance = 1
import math
print(round(math.exp(-distance**2/2),3))
```

Expected output

```text
0.607
```

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-34-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 34.2.2 / Steps 6–7 · Model and app · How can contact-count scaling affect a Gaussian process?</strong></p>

<a id="lesson-34-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

The kernel converts distance into similarity. Changing count units without adjusting preprocessing or the kernel changes that distance, which can change how strongly neighboring observations influence a prediction.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Contact scaling changes that geometry and should be fitted on training inputs.

The user enters a whole contact count. The backend performs the saved subtraction and division once. Sending a pre-scaled decimal breaches the raw-input contract.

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

<a id="quiz-34-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `distance` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-2-2.md) · [Fresh retry](practice/34-2-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-34-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A Gaussian process relies on a notion of closeness defined by its kernel. Contact scaling changes that geometry and should be fitted on training inputs.

**Check your understanding.** How can contact-count scaling affect a Gaussian process?

**Try it.** What does choosing a kernel say about nearby inputs in a Gaussian-process exercise?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-2-2)

**You’re ready to continue when you can explain how a kernel controls which inputs inform each other in Gaussian-process regression** on the closing exercise and explain how you checked your answer.

**Next unit.** [34.2.3 · Share Information Across Groups With Partial Pooling](03-share-information-across-groups-with-partial-pooling.md#share-information-across-groups-with-partial-pooling). There you will explain why a small group’s estimate can borrow information from other groups.

<!-- learning-navigation: start 34.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 6 of 13 in this chapter**
> 📍 Course step 522 of 579 · Current lesson 34.2.2
>
> **[Next → 34.2.3 Share Information Across Groups With Partial Pooling](03-share-information-across-groups-with-partial-pooling.md#share-information-across-groups-with-partial-pooling)**
>
> [← Previous · 34.2.1 Bayesian Linear Regression](01-bayesian-linear-regression.md#bayesian-linear-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-2-2)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/figures/34-2-2.png)

<!-- learning-navigation: end 34.2.2 bottom -->
