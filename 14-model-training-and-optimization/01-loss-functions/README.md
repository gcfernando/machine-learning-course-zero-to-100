<!-- node-id: 14.1; role: topic -->
# Choose what an error costs

**By the end of this unit, you can choose a training loss that reflects which mistakes matter.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [14 Model Training and Optimization](../README.md#model-training-and-optimization) → 14.1 Loss Functions

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 14.1.1 | Section | [Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals) |
| 14.1.2 | Section | [Read a probability loss before thresholding](02-read-a-probability-loss-before-thresholding.md#read-a-probability-loss-before-thresholding) |
| 14.1.3 | Section | [Keep ranking and distance objectives distinct](03-keep-ranking-and-distance-objectives-distinct.md#keep-ranking-and-distance-objectives-distinct) |

**Before you begin.** [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [2.3.2 · Gradient steps and learning rates](../../02-mathematical-foundations/03-optimization/02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [10.2.1 · Fit linear regression with a stable solver](../../10-supervised-learning/02-linear-models-for-regression/01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)

**Build on the parent lesson.** [14 · Model Training and Optimization](../README.md#model-training-and-optimization) introduces how to predict how moving a probability toward its observed answer changes training loss.

**Before you start.** An update changes a model parameter. A loss quantifies prediction error. A gradient gives local directions of increase in that loss. [Revisit 2.3 · Optimization Foundations](../../02-mathematical-foundations/03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective).

<!-- unit-reading-map -->

**In this unit**

[1. Choose what an error costs](#lesson-14-1-part-1) · [2. Work it out · Choose a training loss that reflects which mistakes matter](#lesson-14-1-part-2) · [3. Model and app · Which causes more squared error at a guess of 0.25, a zero or a one?](#lesson-14-1-part-3) · [Practice and answers](#lesson-14-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 14.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 2 of 20 in this chapter**
> 📍 Course step 257 of 579 · Current lesson 14.1
>
> **[Next → 14.1.1 Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals)**
>
> [← Previous · 14 Model training and optimization](../README.md#model-training-and-optimization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-1)

<!-- learning-navigation: end 14.1 top -->

</details>

<a id="lesson-14-1-part-1"></a>

<p class="lesson-band"><strong>Topic 14.1 / Steps 1–3 · Choose what an error costs</strong></p>

<a id="lesson-14-1-step-1"></a>

## 1. Introduction: build intuition

An unweighted error count treats two wrong actions equally. Which causes more squared error at a guess of 0.25, a zero or a one?

Predicting one quarter on a subscribed call gives a much larger squared error than predicting it on a non-subscribed call.

<a id="lesson-14-1-step-2"></a>

## 2. What it is and why it matters

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Squared loss penalizes a large miss more strongly than absolute loss. For errors one and three, squared errors are one and nine, with mean five. Absolute errors average two. The training objective, development selection metric and decision utility can differ, so name each and its units.

**In the shared project.** A loss measures the cost of a prediction error. An objective combines losses into the quantity training seeks to reduce. A gradient describes the direction and rate of change of that quantity as parameters change.

<a id="lesson-14-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Tune settings on development data. A decrease in training loss alone is insufficient evidence of improvement on new calls.

Define the consequence of an error before choosing the loss used to train or evaluate a candidate.

<a id="lesson-14-1-part-2"></a>

<p class="lesson-band"><strong>Topic 14.1 / Steps 4–5 · Work it out · Choose a training loss that reflects which mistakes matter</strong></p>

<a id="lesson-14-1-step-4"></a>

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

![Choose what an error costs. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

<a id="lesson-14-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An unweighted error count treats two wrong actions equally. Use this case to choose a training loss that reflects which mistakes matter.

**Worked reasoning.** If missing a subscription costs more, give that type of error its declared cost before adding losses.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 14.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>errors</code> | <code>[1, 3]</code> |
| Line 2 · <code>values</code> | <code>[5, 2]</code> |
| Terminal · final line | <code>[5.0, 2.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 14-model-training-and-optimization/01-loss-functions/examples/14.1.py`. The [complete script](examples/14.1.py) also writes the displayed plot. Its calculation is

```python
errors=[1,3]
values=[sum(e*e for e in errors)/2,sum(abs(e) for e in errors)/2]
labels=['Mean squared error','Mean absolute error']
print([round(float(v),6) for v in values])
```

Expected output

```text
[5.0, 2.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

**Empirical risk.** On three training cases with losses 1, 0 and 2, the mean empirical loss is 1. Minimizing it uses observed cases; measure generalization on separately held-out rows.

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

<a id="lesson-14-1-part-3"></a>

<p class="lesson-band"><strong>Topic 14.1 / Steps 6–7 · Model and app · Which causes more squared error at a guess of 0.25, a zero or a one?</strong></p>

<a id="lesson-14-1-step-6"></a>

## 6. Show how to apply the concept to a model

An outcome of one. At a guess of 0.25 it gives (0.25 − 1)² = 0.5625, whereas zero gives 0.0625.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-14-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Predicting one quarter on a subscribed call gives a much larger squared error than predicting it on a non-subscribed call.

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

<a id="quiz-14-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use errors two and four. Calculate both means. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.1.md) · [Fresh retry](practice/14.1.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [14.1.1 Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md)
- [14.1.2 Read a probability loss before thresholding](02-read-a-probability-loss-before-thresholding.md)
- [14.1.3 Keep ranking and distance objectives distinct](03-keep-ranking-and-distance-objectives-distinct.md)

<a id="lesson-14-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Predicting one quarter on a subscribed call gives a much larger squared error than predicting it on a non-subscribed call.

**Check your understanding.** Which causes more squared error at a guess of 0.25, a zero or a one?

**Try it.** Which objective directly reflects a large cost for a missed subscriber: an unweighted error count or an explicitly cost-weighted decision loss?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-14-1)

**You’re ready to continue when you can choose a training loss that reflects which mistakes matter** on the closing exercise and explain how you checked your answer.

**Next unit.** [14.1.1 · Regression Losses](01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals). There you will calculate mean absolute error and mean squared error for numerical predictions.

<!-- learning-navigation: start 14.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 2 of 20 in this chapter**
> 📍 Course step 257 of 579 · Current lesson 14.1
>
> **[Next → 14.1.1 Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals)**
>
> [← Previous · 14 Model training and optimization](../README.md#model-training-and-optimization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-1)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.png)

<!-- learning-navigation: end 14.1 bottom -->
