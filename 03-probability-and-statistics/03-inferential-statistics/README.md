<!-- node-id: 3.3; role: topic -->
# Infer from a sample

**By the end of this unit, you can explain what uncertainty remains when a population rate is estimated from a sample.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → 3.3 Inferential Statistics

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 3.3.1 | Section | [Correct an uneven sample](01-sampling-and-estimation.md#correct-an-uneven-sample) |
| 3.3.2 | Section | [Check how surprising a result is](02-hypothesis-testing.md#check-how-surprising-a-result-is) |
| 3.3.3 | Section | [Measure benefit and a guardrail](03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail) |
| 3.3.4 | Section | [Check what interval coverage means](04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means) |
| 3.3.5 | Section | [Choose the randomization unit](05-design-a-randomized-experiment.md#choose-the-randomization-unit) |
| 3.3.6 | Section | [Find where experiment records disappear](06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear) |

**Build on the parent lesson.** [3 · Probability and Statistics](../README.md#probability-and-statistics) introduces how to distinguish a fraction observed in a few calls from a prediction for future calls.

**Before you start.** An estimate uses a sample to describe an unknown quantity. It would often change if you drew a new sample. [Revisit 3.1 · Probability Theory](../01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Infer from a sample](#lesson-3-3-part-1) · [2. Work it out · Explain what uncertainty remains when a population rate is estimated from a sample](#lesson-3-3-part-2) · [3. Model and app · What varies across the bootstrap draws?](#lesson-3-3-part-3) · [Practice and answers](#lesson-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 9 of 18 in this chapter**
> 📍 Course step 55 of 579 · Current lesson 3.3
>
> **[Next → 3.3.1 Correct an uneven sample](01-sampling-and-estimation.md#correct-an-uneven-sample)**
>
> [← Previous · 3.2 Choose a summary that fits the question](../02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3)

<!-- learning-navigation: end 3.3 top -->

</details>

<a id="lesson-3-3-part-1"></a>

<p class="lesson-band"><strong>Topic 3.3 / Steps 1–3 · Infer from a sample</strong></p>

<a id="lesson-3-3-step-1"></a>

## 1. Introduction: build intuition

If another small sample could contain different outcomes, would the sample fraction be exact for the population?

Use interval estimates when the uncertainty of a group rate matters.

<a id="lesson-3-3-step-2"></a>

## 2. What it is and why it matters

A dispatch manager samples four shifts. One had a missed pickup. The observed miss fraction is one quarter. If the shifts were sampled fairly, the fraction estimates a population quantity. Four shifts still leave considerable uncertainty. If a team records only complaints, even a large sample can give a biased answer.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sampling argument for uncertainty. If a group had no chance to enter the data, collecting representative records may matter more than a narrower interval.

Use inference when the observed customers stand for a larger population. A census of the target batch only needs a descriptive summary.

<a id="lesson-3-3-part-2"></a>

<p class="lesson-band"><strong>Topic 3.3 / Steps 4–5 · Work it out · Explain what uncertainty remains when a population rate is estimated from a sample</strong></p>

<a id="lesson-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

<a id="lesson-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If another small sample could contain different outcomes, would the sample fraction be exact for the population?

**Worked reasoning.** Describe the sampling process and the variation that another sample could produce.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>misses</code> | <code>[0, 0, 1, 0]</code> |
| Terminal · final line | <code>0.25</code> |

</details>

**Run the miniature calculation.**

![Four sampled shifts. On time; On time; Missed; On time. One missed pickup among four sampled shifts.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3.py`. [Open the script](examples/3-3.py).

```python
misses = [0, 0, 1, 0]
print(sum(misses), len(misses))
print(sum(misses)/len(misses))
```

Expected output

```text
1 4
0.25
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

<a id="lesson-3-3-part-3"></a>

<p class="lesson-band"><strong>Topic 3.3 / Steps 6–7 · Model and app · What varies across the bootstrap draws?</strong></p>

<a id="lesson-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

Which of the 48 training customers appear, including repetitions. The underlying fitted browser model stays fixed.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Four hand-picked rows are useful for arithmetic but too small for a performance claim.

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

<a id="quiz-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A sample of eight shifts contains two misses. Compare it with the worked sample. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

One missed pickup among four sampled shifts. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3.md) · [Fresh retry](practice/3-3.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use interval estimates when the uncertainty of a group rate matters. Four hand-picked rows are useful for arithmetic but too small for a performance claim.

**Check your understanding.** What varies across the bootstrap draws?

**Try it.** A learner reports two subscriptions in four calls as a population rate. What evidence should accompany the estimate?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-3)

**You’re ready to continue when you can explain what uncertainty remains when a population rate is estimated from a sample** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.3.1 · Sampling and Estimation](01-sampling-and-estimation.md#correct-an-uneven-sample). There you will calculate a population estimate using declared group weights.

<!-- learning-navigation: start 3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 9 of 18 in this chapter**
> 📍 Course step 55 of 579 · Current lesson 3.3
>
> **[Next → 3.3.1 Correct an uneven sample](01-sampling-and-estimation.md#correct-an-uneven-sample)**
>
> [← Previous · 3.2 Choose a summary that fits the question](../02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3.png)

<!-- learning-navigation: end 3.3 bottom -->
