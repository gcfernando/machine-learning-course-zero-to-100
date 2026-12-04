<!-- node-id: 3.3.4; role: section -->
# Check what interval coverage means

**By the end of this unit, you can check an interval procedure by counting how often it covers a known value.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.3 Inferential Statistics](README.md#infer-from-a-sample) → 3.3.4 Sampling Distributions, Intervals and Resampling

**Build on the parent lesson.** [3.3 · Inferential Statistics](README.md#infer-from-a-sample) introduces how to explain what uncertainty remains when a population rate is estimated from a sample.

**Before you start.** An estimate uses a sample to describe an unknown quantity. It would often change if you drew a new sample. [Revisit 3.1 · Probability Theory](../01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Check what interval coverage means](#lesson-3-3-4-part-1) · [2. Work it out · Check an interval procedure by counting how often it covers a known value](#lesson-3-3-4-part-2) · [3. Model and app · Does the one computed interval prove 95% coverage?](#lesson-3-3-4-part-3) · [Practice and answers](#lesson-3-3-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 13 of 18 in this chapter**
> 📍 Course step 59 of 579 · Current lesson 3.3.4
>
> **[Next → 3.3.5 Choose the randomization unit](05-design-a-randomized-experiment.md#choose-the-randomization-unit)**
>
> [← Previous · 3.3.3 Measure benefit and a guardrail](03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-4)

<!-- learning-navigation: end 3.3.4 top -->

</details>

<a id="lesson-3-3-4-part-1"></a>

<p class="lesson-band"><strong>Section 3.3.4 / Steps 1–3 · Check what interval coverage means</strong></p>

<a id="lesson-3-3-4-step-1"></a>

## 1. Introduction: build intuition

In a simulation the true rate is known. Does the one computed interval prove 95% coverage?

Check nominal interval coverage by repeating the entire sampling procedure in a known simulation.

<a id="lesson-3-3-4-step-2"></a>

## 2. What it is and why it matters

Imagine a population with exactly equal chances of success and failure. Enumerate independent samples of four observations. Use a simple interval centered on the sample proportion with radius one quarter. A sample with zero successes returns [0, 0.25] and misses the true value 0.5. Four successes also misses. Fourteen of sixteen possible samples cover 0.5. Measuring coverage requires repeating the sampling procedure. This example interval has no promised 95% coverage.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-3-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sampling argument for uncertainty. If a group had no chance to enter the data, collecting representative records may matter more than a narrower interval.

Study interval coverage by repeating the entire sampling procedure. A single observed interval cannot tell you its own long-run coverage.

<a id="lesson-3-3-4-part-2"></a>

<p class="lesson-band"><strong>Section 3.3.4 / Steps 4–5 · Work it out · Check an interval procedure by counting how often it covers a known value</strong></p>

<a id="lesson-3-3-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

<a id="lesson-3-3-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** In a simulation the true rate is known. Use this case to check an interval procedure by counting how often it covers a known value.

**Worked reasoning.** Circle each interval that contains it. Eight circles in ten runs give an observed coverage of 80% for those ten runs.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.3.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>covered</code> | <code>14</code> |
| Terminal · final line | <code>14 16 0.875</code> |

</details>

**Run the miniature calculation.**

![Intervals from four binary trials. 0 successes: miss; 1–3: cover; 4: miss. Only the all-zero and all-one sequences miss 0.5 with radius 0.25.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-4.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-4.py`. [Open the script](examples/3-3-4.py).

```python
from itertools import product
samples = list(product([0,1],repeat=4))
covered = sum(abs(sum(s)/4-0.5)<=0.25 for s in samples)
print(covered, len(samples), covered/len(samples))
```

Expected output

```text
14 16 0.875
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

<a id="lesson-3-3-4-part-3"></a>

<p class="lesson-band"><strong>Section 3.3.4 / Steps 6–7 · Model and app · Does the one computed interval prove 95% coverage?</strong></p>

<a id="lesson-3-3-4-step-6"></a>

## 6. Show how to apply the concept to a model

One interval can contain or miss a specified truth. Coverage refers to many intervals produced by the same procedure.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-3-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check nominal interval coverage by repeating the entire sampling procedure in a known simulation.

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

<a id="quiz-3-3-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Reduce the radius to zero. How many intervals still cover 0.5? Explain which samples count. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Only the all-zero and all-one sequences miss 0.5 with radius 0.25. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-4.md) · [Fresh retry](practice/3-3-4.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-3-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Check nominal interval coverage by repeating the entire sampling procedure in a known simulation.

**Check your understanding.** Does the one computed interval prove 95% coverage?

**Try it.** In a simulation, 92 of 100 constructed intervals contain the known rate. What did you measure?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-3-4)

**You’re ready to continue when you can check an interval procedure by counting how often it covers a known value** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.3.5 · Design a Randomized Experiment](05-design-a-randomized-experiment.md#choose-the-randomization-unit). There you will choose a randomization unit that keeps linked calls under one policy.

<!-- learning-navigation: start 3.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 13 of 18 in this chapter**
> 📍 Course step 59 of 579 · Current lesson 3.3.4
>
> **[Next → 3.3.5 Choose the randomization unit](05-design-a-randomized-experiment.md#choose-the-randomization-unit)**
>
> [← Previous · 3.3.3 Measure benefit and a guardrail](03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-4)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-4.png)

<!-- learning-navigation: end 3.3.4 bottom -->
