<!-- node-id: 14.1.3; role: section -->
# Keep ranking and distance objectives distinct

**By the end of this unit, you can distinguish a loss for ordering from a loss for accurate probabilities.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [14 Model Training and Optimization](../README.md#model-training-and-optimization) → [14.1 Loss Functions](README.md#choose-what-an-error-costs) → 14.1.3 Other Losses

**Before you begin.** [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [2.3.2 · Gradient steps and learning rates](../../02-mathematical-foundations/03-optimization/02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [10.2.1 · Fit linear regression with a stable solver](../../10-supervised-learning/02-linear-models-for-regression/01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)

**Build on the parent lesson.** [14.1 · Loss Functions](README.md#choose-what-an-error-costs) introduces how to choose a training loss that reflects which mistakes matter.

**Before you start.** An update changes a model parameter. A loss quantifies prediction error. A gradient gives local directions of increase in that loss. [Revisit 2.3 · Optimization Foundations](../../02-mathematical-foundations/03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective).

<!-- unit-reading-map -->

**In this unit**

[1. Keep ranking and distance objectives distinct](#lesson-14-1-3-part-1) · [2. Work it out · Distinguish a loss for ordering from a loss for accurate probabilities](#lesson-14-1-3-part-2) · [3. Model and app · Can the model rank the two identical email requests differently?](#lesson-14-1-3-part-3) · [Practice and answers](#lesson-14-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 14.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 5 of 20 in this chapter**
> 📍 Course step 260 of 579 · Current lesson 14.1.3
>
> **[Next → 14.2 Take a step using the objective slope](../02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)**
>
> [← Previous · 14.1.2 Read a probability loss before thresholding](02-read-a-probability-loss-before-thresholding.md#read-a-probability-loss-before-thresholding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-1-3)

<!-- learning-navigation: end 14.1.3 top -->

</details>

<a id="lesson-14-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 14.1.3 / Steps 1–3 · Keep ranking and distance objectives distinct</strong></p>

<a id="lesson-14-1-3-step-1"></a>

## 1. Introduction: build intuition

Scores [0.2, 0.4] and [0.5, 0.9] rank two calls in the same order. Can the model rank the two identical email requests differently?

Ranking asks which call should come first.

<a id="lesson-14-1-3-step-2"></a>

## 2. What it is and why it matters

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

A pairwise ranking loss asks whether a preferred item has a larger score. A softplus pairwise loss is log(1+exp(-difference)); a correct positive difference costs less. Listwise objectives compare whole ranked lists; LambdaRank and LambdaMART use metric-related gradient weighting. Contrastive objectives compare similar and dissimilar pairs, while a triplet loss requires a positive item closer than a negative by a margin. KL divergence compares specified probability distributions and is asymmetric.

**In the shared project.** A loss measures the cost of a prediction error. An objective combines losses into the quantity training seeks to reduce. A gradient describes the direction and rate of change of that quantity as parameters change.

<a id="lesson-14-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Tune settings on development data. A decrease in training loss alone is insufficient evidence of improvement on new calls.

Use ranking losses for relative order and distance losses for numerical closeness to a reference.

<a id="lesson-14-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 14.1.3 / Steps 4–5 · Work it out · Distinguish a loss for ordering from a loss for accurate probabilities</strong></p>

<a id="lesson-14-1-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

**Miniature example.**

![Keep ranking and distance objectives distinct. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.3.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

<a id="lesson-14-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Scores [0.2, 0.4] and [0.5, 0.9] rank two calls in the same order. Use this case to distinguish a loss for ordering from a loss for accurate probabilities.

**Worked reasoning.** Their errors as probability estimates can differ.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 14.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>differences</code> | <code>[2, -2]</code> |
| Line 3 · <code>values</code> | <code>[0.126928, 2.12693]</code> |
| Terminal · final line | <code>[0.126928, 2.126928]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 14-model-training-and-optimization/01-loss-functions/examples/14.1.3.py`. The [complete script](examples/14.1.3.py) also writes the displayed plot. Its calculation is

```python
from math import log,exp
differences=[2.,-2.]
values=[log(1+exp(-d)) for d in differences]
labels=['Preferred score ahead by 2','Preferred score behind by 2']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.126928, 2.126928]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<details markdown="1"><summary>Shared project comparison · identity</summary>

**Hand check on the call records.** Compare the two dates and event IDs before removing anything. Preserve both opportunities, keep them together in the split, and score both from their identical inputs.

From the course folder run `python projects/pre-call/course_cases.py identity`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (identity)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `observed_outcomes` = `[0, 1]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for row in train[2:4]:
        print(row["call_id"], row["customer_id"], row["prior_contacts"],
              row["channel"], row["subscribed_within_7d"])

</details>

<a id="lesson-14-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 14.1.3 / Steps 6–7 · Model and app · Can the model rank the two identical email requests differently?</strong></p>

<a id="lesson-14-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

Ranking asks which call should come first. Two identical requests tie even if their observed outcomes differ.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-14-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Two identical requests tie even if their observed outcomes differ.

Two users can send the same model inputs for separate events. Their identical scores remain valid responses even if their later answers differ.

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

<a id="quiz-14-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Calculate the pairwise loss for differences one and minus one. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.1.3.md) · [Fresh retry](practice/14.1.3.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-14-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Ranking asks which call should come first. Two identical requests tie even if their observed outcomes differ.

**Check your understanding.** Can the model rank the two identical email requests differently?

**Try it.** Two scoring rules produce the same ordering of customers but very different numerical probabilities. Which kind of loss can distinguish them?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-14-1-3)

**You’re ready to continue when you can distinguish a loss for ordering from a loss for accurate probabilities** on the closing exercise and explain how you checked your answer.

**Next unit.** [14.2 · Optimization Algorithms](../02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope). There you will calculate one gradient-descent update from a slope and a step size.

<!-- learning-navigation: start 14.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 5 of 20 in this chapter**
> 📍 Course step 260 of 579 · Current lesson 14.1.3
>
> **[Next → 14.2 Take a step using the objective slope](../02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)**
>
> [← Previous · 14.1.2 Read a probability loss before thresholding](02-read-a-probability-loss-before-thresholding.md#read-a-probability-loss-before-thresholding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-1-3)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.3.png)

<!-- learning-navigation: end 14.1.3 bottom -->
