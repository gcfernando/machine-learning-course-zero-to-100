<!-- node-id: 3.1.4; role: section -->
# Compare individual outcomes with sample means

**By the end of this unit, you can distinguish one binary observation from an average of many observations.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.1 Probability Theory](README.md#count-possible-outcomes) → 3.1.4 Limit Theorems

**Build on the parent lesson.** [3.1 · Probability Theory](README.md#count-possible-outcomes) introduces how to calculate a probability from equally likely recorded events.

**Before you start.** A sample is the set of observations you have. A population is the larger group you want to say something about. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Compare individual outcomes with sample means](#lesson-3-1-4-part-1) · [2. Work it out · Distinguish one binary observation from an average of many observations](#lesson-3-1-4-part-2) · [3. Model and app · Why is a customer-level resample preferable to sampling 96 isolated labels here?](#lesson-3-1-4-part-3) · [Practice and answers](#lesson-3-1-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 6 of 18 in this chapter**
> 📍 Course step 52 of 579 · Current lesson 3.1.4
>
> **[Next → 3.1.5 Average within and across routes](05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes)**
>
> [← Previous · 3.1.3 Choose a count model](03-common-probability-distributions.md#choose-a-count-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1-4)

<!-- learning-navigation: end 3.1.4 top -->

</details>

<a id="lesson-3-1-4-part-1"></a>

<p class="lesson-band"><strong>Section 3.1.4 / Steps 1–3 · Compare individual outcomes with sample means</strong></p>

<a id="lesson-3-1-4-step-1"></a>

## 1. Introduction: build intuition

Can one fair coin toss be very far from one half?

Repeated samples can stabilize a mean even when individual outcomes still vary.

<a id="lesson-3-1-4-step-2"></a>

## 2. What it is and why it matters

Always: its value is zero or one. Repeated independent tosses average out. Across all sixteen possibilities for four tosses, the mean can be 0, 0.25, 0.5, 0.75 or 1. Six sequences give exactly 0.5. The law of large numbers explains concentration near the expectation. The central limit theorem describes the scaled fluctuations under conditions such as independent identically distributed trials with finite variance.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-1-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use observed counts to describe the sample. Generalizing to new callers also requires a reason the sample represents them.

Use individual flags to describe single opportunities and sample means to describe groups. Their possible values and variability differ.

<a id="lesson-3-1-4-part-2"></a>

<p class="lesson-band"><strong>Section 3.1.4 / Steps 4–5 · Work it out · Distinguish one binary observation from an average of many observations</strong></p>

<a id="lesson-3-1-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

<a id="lesson-3-1-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Can one call be one quarter of a subscription?

**Worked reasoning.** Its recorded flag is zero or one. A group with one yes among four calls has an average of one quarter.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.1.4.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>1 0.25</code> |
| Terminal · final line | <code>4 0.0625</code> |

</details>

**Run the miniature calculation.**

![Distribution of four-toss sample means. 0 : 1 way; 0.25 : 4; 0.5 : 6; 0.75 : 4; 1 : 1. Center and tails have different numbers of equally likely sequences.](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-4.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1-4.py`. [Open the script](examples/3-1-4.py).

```python
from itertools import product
from statistics import pvariance
for n in [1, 4]:
    means = [sum(x)/n for x in product([0,1],repeat=n)]
    print(n, pvariance(means))
```

Expected output

```text
1 0.25
4 0.0625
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

<a id="lesson-3-1-4-part-3"></a>

<p class="lesson-band"><strong>Section 3.1.4 / Steps 6–7 · Model and app · Why is a customer-level resample preferable to sampling 96 isolated labels here?</strong></p>

<a id="lesson-3-1-4-step-6"></a>

## 6. Show how to apply the concept to a model

It preserves the dependence between opportunities for the same person. More resamples improve numerical precision of the calculation, not the number of people observed.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-1-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Keep both calls for each sampled customer.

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

<a id="quiz-3-1-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Enumerate two tosses. Predict the variance of their mean before running. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Center and tails have different numbers of equally likely sequences. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1-4.md) · [Fresh retry](practice/3-1-4.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-1-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Repeated samples can stabilize a mean even when individual outcomes still vary. Keep both calls for each sampled customer.

**Check your understanding.** Why is a customer-level resample preferable to sampling 96 isolated labels here?

**Try it.** Can an individual subscription flag and the average of four such flags both equal 0.25?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-1-4)

**You’re ready to continue when you can distinguish one binary observation from an average of many observations** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.1.5 · Conditional Expectation and Transformed Variables](05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes). There you will combine group-specific subscription rates using group sizes.

<!-- learning-navigation: start 3.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 6 of 18 in this chapter**
> 📍 Course step 52 of 579 · Current lesson 3.1.4
>
> **[Next → 3.1.5 Average within and across routes](05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes)**
>
> [← Previous · 3.1.3 Choose a count model](03-common-probability-distributions.md#choose-a-count-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1-4)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-4.png)

<!-- learning-navigation: end 3.1.4 bottom -->
