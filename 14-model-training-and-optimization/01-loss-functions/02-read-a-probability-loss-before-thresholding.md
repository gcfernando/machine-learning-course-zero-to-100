<!-- node-id: 14.1.2; role: section -->
# Read a probability loss before thresholding

**By the end of this unit, you can calculate the squared probability error for one binary outcome.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [14 Model Training and Optimization](../README.md#model-training-and-optimization) → [14.1 Loss Functions](README.md#choose-what-an-error-costs) → 14.1.2 Classification Losses

**Before you begin.** [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [2.3.2 · Gradient steps and learning rates](../../02-mathematical-foundations/03-optimization/02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [10.2.1 · Fit linear regression with a stable solver](../../10-supervised-learning/02-linear-models-for-regression/01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)

**Build on the parent lesson.** [14.1 · Loss Functions](README.md#choose-what-an-error-costs) introduces how to choose a training loss that reflects which mistakes matter.

**Before you start.** An update changes a model parameter. A loss quantifies prediction error. A gradient gives local directions of increase in that loss. [Revisit 2.3 · Optimization Foundations](../../02-mathematical-foundations/03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective).

<!-- unit-reading-map -->

**In this unit**

[1. Read a probability loss before thresholding](#lesson-14-1-2-part-1) · [2. Work it out · Calculate the squared probability error for one binary outcome](#lesson-14-1-2-part-2) · [3. Model and app · Why evaluate a probability before applying its cutoff?](#lesson-14-1-2-part-3) · [Practice and answers](#lesson-14-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 14.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 4 of 20 in this chapter**
> 📍 Course step 259 of 579 · Current lesson 14.1.2
>
> **[Next → 14.1.3 Keep ranking and distance objectives distinct](03-keep-ranking-and-distance-objectives-distinct.md#keep-ranking-and-distance-objectives-distinct)**
>
> [← Previous · 14.1.1 Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-1-2)

<!-- learning-navigation: end 14.1.2 top -->

</details>

<a id="lesson-14-1-2-part-1"></a>

<p class="lesson-band"><strong>Section 14.1.2 / Steps 1–3 · Read a probability loss before thresholding</strong></p>

<a id="lesson-14-1-2-step-1"></a>

## 1. Introduction: build intuition

For a yes outcome and a guess of 0.7, subtract one and square. Why evaluate a probability before applying its cutoff?

The probability can be wrong even if the cutoff happens to produce the desired action.

<a id="lesson-14-1-2-step-2"></a>

## 2. What it is and why it matters

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

For a true event, probability 0.8 incurs negative log 0.8, while probability 0.2 incurs a larger loss. Log loss evaluates probabilities. Accuracy evaluates thresholded labels. Categorical cross-entropy uses the probability of the true class. Hinge loss uses a signed margin. Focal loss downweights easy examples through a stated exponent and weighting. Label smoothing mixes a hard class target with a declared reference distribution.

**In the shared project.** A loss measures the cost of a prediction error. An objective combines losses into the quantity training seeks to reduce. A gradient describes the direction and rate of change of that quantity as parameters change.

<a id="lesson-14-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Tune settings on development data. A decrease in training loss alone is insufficient evidence of improvement on new calls.

Use probability losses before thresholding when confidence as well as action matters.

<a id="lesson-14-1-2-part-2"></a>

<p class="lesson-band"><strong>Section 14.1.2 / Steps 4–5 · Work it out · Calculate the squared probability error for one binary outcome</strong></p>

<a id="lesson-14-1-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![Read a probability loss before thresholding. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.2.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

<a id="lesson-14-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For a yes outcome and a guess of 0.7, subtract one and square. Use this case to calculate the squared probability error for one binary outcome.

**Worked reasoning.** The contribution is 0.09, computed before any yes-or-no action is chosen.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 14.1.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>probabilities</code> | <code>[0.8, 0.2]</code> |
| Line 3 · <code>values</code> | <code>[0.223144, 1.60944]</code> |
| Terminal · final line | <code>[0.223144, 1.609438]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 14-model-training-and-optimization/01-loss-functions/examples/14.1.2.py`. The [complete script](examples/14.1.2.py) also writes the displayed plot. Its calculation is

```python
from math import log
probabilities=[.8,.2]
values=[-log(p) for p in probabilities]
labels=['True-event p=0.8','True-event p=0.2']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.223144, 1.609438]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-14-1-2-part-3"></a>

<p class="lesson-band"><strong>Section 14.1.2 / Steps 6–7 · Model and app · Why evaluate a probability before applying its cutoff?</strong></p>

<a id="lesson-14-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

The probability can be wrong even if the cutoff happens to produce the desired action. Score it before applying the cutoff.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-14-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Score it before applying the cutoff.

The browser rounds only for display. The backend compares the unrounded probability to the saved cutoff before returning the action.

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

<a id="quiz-14-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For true events with probabilities 0.9 and 0.1, calculate both log losses. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.1.2.md) · [Fresh retry](practice/14.1.2.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-14-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The probability can be wrong even if the cutoff happens to produce the desired action. Score it before applying the cutoff.

**Check your understanding.** Why evaluate a probability before applying its cutoff?

**Try it.** A positive call receives probability 0.8. What is its Brier contribution before applying a contact threshold?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-14-1-2)

**You’re ready to continue when you can calculate the squared probability error for one binary outcome** on the closing exercise and explain how you checked your answer.

**Next unit.** [14.1.3 · Other Losses](03-keep-ranking-and-distance-objectives-distinct.md#keep-ranking-and-distance-objectives-distinct). There you will distinguish a loss for ordering from a loss for accurate probabilities.

<!-- learning-navigation: start 14.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 4 of 20 in this chapter**
> 📍 Course step 259 of 579 · Current lesson 14.1.2
>
> **[Next → 14.1.3 Keep ranking and distance objectives distinct](03-keep-ranking-and-distance-objectives-distinct.md#keep-ranking-and-distance-objectives-distinct)**
>
> [← Previous · 14.1.1 Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-1-2)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.2.png)

<!-- learning-navigation: end 14.1.2 bottom -->
