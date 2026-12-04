<!-- node-id: 10.2.7; role: section -->
# Combine occurrence and positive count size

**By the end of this unit, you can combine the chance of any event with the expected count when events occur.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [10 Supervised Learning](../README.md#supervised-learning) → [10.2 Linear Models for Regression](README.md#a-fitted-line-on-measured-inputs) → 10.2.7 Model Counts With Many Zeros

**Before you begin.** [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) · [1.2.4 · Choose a library around a checked interface](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)

**Build on the parent lesson.** [10.2 · Linear Models for Regression](README.md#a-fitted-line-on-measured-inputs) introduces how to read a prediction and its units from a fitted straight line.

**Before you start.** A coefficient is a multiplier for one input. An intercept is the starting value added even when inputs are zero. [Revisit 2.1 · Linear Algebra](../../02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Combine occurrence and positive count size](#lesson-10-2-7-part-1) · [2. Work it out · Combine the chance of any event with the expected count when events occur](#lesson-10-2-7-part-2) · [3. Model and app · What measurement would a two-part purchase-size model still need?](#lesson-10-2-7-part-3) · [Practice and answers](#lesson-10-2-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 10.2.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 10 of 23 in this chapter**
> 📍 Course step 193 of 579 · Current lesson 10.2.7
>
> **[Next → 10.3 Predict an event before choosing an action](../03-linear-models-for-classification/README.md#predict-an-event-before-choosing-an-action)**
>
> [← Previous · 10.2.6 Return a transformed target to currency units](06-return-a-transformed-target-to-currency-units.md#return-a-transformed-target-to-currency-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-2-7)

<!-- learning-navigation: end 10.2.7 top -->

</details>

<a id="lesson-10-2-7-part-1"></a>

<p class="lesson-band"><strong>Section 10.2.7 / Steps 1–3 · Combine occurrence and positive count size</strong></p>

<a id="lesson-10-2-7-step-1"></a>

## 1. Introduction: build intuition

Suppose half the callers have zero future contacts and the rest average two. What measurement would a two-part purchase-size model still need?

The file records whether a subscription occurred.

<a id="lesson-10-2-7-step-2"></a>

## 2. What it is and why it matters

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

If a count is positive on one of four days and has average size eight on those days, its expected value is one quarter times eight, or two. A hurdle model separates the chance of any occurrence from the strictly positive count distribution. A zero-inflated model can also produce zeros from its count component. The accompanying reference activity compares a pooled empirical count baseline with a two-part conditional empirical model on the same held-out counts.

**In the shared project.** Supervised learning uses examples with known answers. Regression predicts a number such as a duration. Classification predicts a category or its probability. Here the category is subscription within seven days.

<a id="lesson-10-2-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a fitted relationship to predict the specified numerical target. Change the evaluation and response if the user instead needs categories or several outputs.

Use a two-part model when the occurrence of a positive count and its size represent distinct processes.

<a id="lesson-10-2-7-part-2"></a>

<p class="lesson-band"><strong>Section 10.2.7 / Steps 4–5 · Work it out · Combine the chance of any event with the expected count when events occur</strong></p>

<a id="lesson-10-2-7-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Two subscriptions appear among four opportunities, and the same customer contributes two rows.

**Miniature example.**

![Quiet days have expected count 2; busy days have expected count 4.5. The zero probability and positive size are fitted on training days.](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.7.png)

Read the expected-count axis as events per day. A count expectation may be fractional. Individual positive-count draws still use the empirical distribution of strictly positive training counts.

<a id="lesson-10-2-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose half the callers have zero future contacts and the rest average two. Use this case to combine the chance of any event with the expected count when events occur.

**Worked reasoning.** Across all callers the expected count is one. The two parts answer different questions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 10.2.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 7 · <code>training</code> | <code>{&#x27;quiet&#x27;: [0, 0, 0, 8], &#x27;busy&#x27;: [0, 4, 6, 8]}</code> |
| Line 12 · <code>predicted</code> | <code>{&#x27;quiet&#x27;: 2, &#x27;busy&#x27;: 4.5}</code> |
| Line 22 · <code>positive_mae</code> | <code>1.33333</code> |
| Terminal · final line | <code>predicted zero share and positive-size MAE 0.5 1.3333</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Each day type has four training counts. Fit its event frequency and positive-count empirical distribution before opening the six later counts. The pooled baseline uses all eight training days. Both candidates are compared on the same six later days; no later count changes either fit.

From the course folder run `python 10-supervised-learning/02-linear-models-for-regression/examples/10.2.7.py`. The [complete file](examples/10.2.7.py) also draws the local figure. Its numerical calculation is

```python
from statistics import mean
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

training={"quiet":[0,0,0,8],"busy":[0,4,6,8]}
fitted={}
for group,counts in training.items():
    positive=[value for value in counts if value>0]
    fitted[group]=(len(positive)/len(counts),mean(positive))
predicted={group:probability*size for group,(probability,size) in fitted.items()}
print("positive probability and size",fitted)
print("expected counts",predicted)
assert predicted["quiet"]==2
later=[("quiet",0),("quiet",0),("quiet",8),("busy",4),("busy",0),("busy",8)]
all_training=training["quiet"]+training["busy"]
baseline=mean(all_training)
baseline_mae=mean(abs(y-baseline) for _,y in later)
hurdle_mae=mean(abs(y-predicted[group]) for group,y in later)
zero_share=mean(1-fitted[group][0] for group,_ in later)
positive_mae=mean(abs(y-fitted[group][1]) for group,y in later if y>0)
print("baseline and hurdle MAE",round(baseline_mae,4),round(hurdle_mae,4))
print("predicted zero share and positive-size MAE",zero_share,round(positive_mae,4))

```

Expected output

```text
positive probability and size {'quiet': (0.25, 8), 'busy': (0.75, 6)}
expected counts {'quiet': 2.0, 'busy': 4.5}
baseline and hurdle MAE 3.3333 3.0833
predicted zero share and positive-size MAE 0.5 1.3333
```

The bracketed values are daily event counts. Each fitted pair contains probability of a positive day and mean positive size. Their product is the expected daily count. The positive-size error uses only later days with nonzero counts. The all-count error uses all six later days. Predicted zero share is averaged over those six day types.

<details markdown="1"><summary>Shared project comparison · frequency</summary>

**Hand check on the call records.** Add the outcome flags: 1 + 0 + 0 + 1 = 2. Divide by four calls to get 0.5. Extending the same count to all training calls gives 28/96, about 0.292.

From the course folder run `python projects/pre-call/course_cases.py frequency`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (frequency)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `share` = `0.5`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [row["subscribed_within_7d"] for row in train[:4]]
    print(sum(flags), len(flags), sum(flags) / len(flags))

</details>

<a id="lesson-10-2-7-part-3"></a>

<p class="lesson-band"><strong>Section 10.2.7 / Steps 6–7 · Model and app · What measurement would a two-part purchase-size model still need?</strong></p>

<a id="lesson-10-2-7-step-6"></a>

## 6. Show how to apply the concept to a model

The file records whether a subscription occurred. It supplies no positive purchase amount with which to fit the second part of a two-part model.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-10-2-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

It supplies no positive purchase amount with which to fit the second part of a two-part model.

The displayed estimate is for the entered count and channel. To show a sample proportion instead you would need to define which historical calls belong in its denominator.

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

<a id="quiz-10-2-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A new type of day has a positive-count probability of 0.4 and mean positive size five. Calculate its expected count and compare it with another type having probability 0.2 and positive mean size ten. Explain what differs despite equal means.

<details><summary><strong>Optional hint</strong></summary>

Multiply probability by positive mean size, then inspect the chance of zero.
</details>

[Worked answer](solutions/10.2.7.md) · [Fresh retry](practice/10.2.7.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)

<a id="lesson-10-2-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The file records whether a subscription occurred. It supplies no positive purchase amount with which to fit the second part of a two-part model.

**Check your understanding.** What measurement would a two-part purchase-size model still need?

**Try it.** Suppose the chance of any future contact is 0.4 and the expected count when positive is 3. What is the overall expected count?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-10-2-7)

**You’re ready to continue when you can combine the chance of any event with the expected count when events occur** on the closing exercise and explain how you checked your answer.

**Next unit.** [10.3 · Linear Models for Classification](../03-linear-models-for-classification/README.md#predict-an-event-before-choosing-an-action). There you will separate a classifier’s numerical score from its chosen action.

<!-- learning-navigation: start 10.2.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 10 of 23 in this chapter**
> 📍 Course step 193 of 579 · Current lesson 10.2.7
>
> **[Next → 10.3 Predict an event before choosing an action](../03-linear-models-for-classification/README.md#predict-an-event-before-choosing-an-action)**
>
> [← Previous · 10.2.6 Return a transformed target to currency units](06-return-a-transformed-target-to-currency-units.md#return-a-transformed-target-to-currency-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-2-7)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.7.png)

<!-- learning-navigation: end 10.2.7 bottom -->
