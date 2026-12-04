<!-- node-id: 3.3.6; role: section -->
# Find where experiment records disappear

**By the end of this unit, you can trace an experiment from assignment through logging to observed outcomes.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.3 Inferential Statistics](README.md#infer-from-a-sample) → 3.3.6 Check That an A/B Test Ran as Planned

**Build on the parent lesson.** [3.3 · Inferential Statistics](README.md#infer-from-a-sample) introduces how to explain what uncertainty remains when a population rate is estimated from a sample.

**Before you start.** An estimate uses a sample to describe an unknown quantity. It would often change if you drew a new sample. [Revisit 3.1 · Probability Theory](../01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Find where experiment records disappear](#lesson-3-3-6-part-1) · [2. Work it out · Trace an experiment from assignment through logging to observed outcomes](#lesson-3-3-6-part-2) · [3. Model and app · Can 384 accepted rows establish that every eligible customer entered an experiment?](#lesson-3-3-6-part-3) · [Practice and answers](#lesson-3-3-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.3.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 15 of 18 in this chapter**
> 📍 Course step 61 of 579 · Current lesson 3.3.6
>
> **[Next → 3.4 Update an uncertain success rate](../04-bayesian-statistics/README.md#update-an-uncertain-success-rate)**
>
> [← Previous · 3.3.5 Choose the randomization unit](05-design-a-randomized-experiment.md#choose-the-randomization-unit)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-6)

<!-- learning-navigation: end 3.3.6 top -->

</details>

<a id="lesson-3-3-6-part-1"></a>

<p class="lesson-band"><strong>Section 3.3.6 / Steps 1–3 · Find where experiment records disappear</strong></p>

<a id="lesson-3-3-6-step-1"></a>

## 1. Introduction: build intuition

Can 384 accepted rows establish that every eligible customer entered an experiment?

Trace eligibility, assignment and observation with separate counts before interpreting experiment results.

<a id="lesson-3-3-6-step-2"></a>

## 2. What it is and why it matters

A planned equal split of 1,000 assignments gives an expectation of 500 in each arm. With 620 and 380, each arm differs by 120 from expectation. The Pearson statistic adds squared discrepancies divided by expected counts: 28.8 plus 28.8 gives 57.6. Next consider balanced assignment with 100 missing B exposures. The assignment statistic is zero and still misses the logging defect. Diagnose the earliest faulty step before estimating any effect.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-3-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sampling argument for uncertainty. If a group had no chance to enter the data, collecting representative records may matter more than a narrower interval.

Audit assignment, exposure and observation separately whenever records can disappear between stages of an experiment.

<a id="lesson-3-3-6-part-2"></a>

<p class="lesson-band"><strong>Section 3.3.6 / Steps 4–5 · Work it out · Trace an experiment from assignment through logging to observed outcomes</strong></p>

<a id="lesson-3-3-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| malformed-1 | yesterday | blank | phone | 2025-01-11 |
| malformed-2 | 2025-01-01 | -3 | phone | 2025-01-11 |

The first event appears twice with the same ID. The last two records violate different field rules.

![The audit reconciles all incoming records](../../assets/figures/pre-call/intake.png)

*The audit reconciles all incoming records.*

<a id="lesson-3-3-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose ten people are assigned and nine requests appear. Use this case to trace an experiment from assignment through logging to observed outcomes.

**Worked reasoning.** Check the missing request before computing any outcome rate. Assignment and an observed response count different events.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.3.6.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>0.0 0 0</code> |
| Terminal · final line | <code>0.0 0 100</code> |

</details>

**Run the miniature calculation.**

![Track distinct customers. Assigned B: 500; Exposed B: 400; Missing: 100. Balanced assignment can coexist with missing exposure records.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-6.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-6.py`. [Open the script](examples/3-3-6.py).

```python
for a,b,logged_a,logged_b in [(500,500,500,500),(620,380,620,380),(500,500,500,400)]:
    expected = (a+b)/2
    statistic = (a-expected)**2/expected + (b-expected)**2/expected
    print(statistic, a-logged_a, b-logged_b)
```

Expected output

```text
0.0 0 0
57.6 0 0
0.0 0 100
```

Run the [A/A audit](../../projects/data-audit/README.md) to trace actual IDs through each stage.

<details markdown="1"><summary>Shared project comparison · intake</summary>

**Hand check on the call records.** Keep one copy of the replay. Put the unparseable date and negative count in the rejection report. Reconcile all 388 source rows as 384 accepted + 2 replays + 2 rejected.

From the course folder run `python projects/pre-call/course_cases.py intake`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (intake)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `disposition` = `{"accepted": 384, "duplicate": 2, "quarantine": 2}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from collections import Counter
    from contract import clean
    from orientation import read_calls
    accepted, audit, rejected = clean(read_calls())
    print(len(accepted), Counter(row["status"] for row in audit), len(rejected))

</details>

<a id="lesson-3-3-6-part-3"></a>

<p class="lesson-band"><strong>Section 3.3.6 / Steps 6–7 · Model and app · Can 384 accepted rows establish that every eligible customer entered an experiment?</strong></p>

<a id="lesson-3-3-6-step-6"></a>

## 6. Show how to apply the concept to a model

No. The intake audit reconciles recorded rows. There is no separate eligibility or randomization log in this fixture.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-3-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Trace eligibility, assignment and observation with separate counts before interpreting experiment results.

The form submits one new opportunity. Offline deduplication uses event IDs in the source file; the scoring form needs only its two inputs.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-3-3-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> If both groups receive 300 assignments but B logs only 285 exposures, what fails? Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Balanced assignment can coexist with missing exposure records. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-6.md) · [Fresh retry](practice/3-3-6.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-3-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Trace eligibility, assignment and observation with separate counts before interpreting experiment results.

**Check your understanding.** Can 384 accepted rows establish that every eligible customer entered an experiment?

**Try it.** A hypothetical experiment assigns 50 customers, logs 47 first requests and receives 40 mature labels. Which two gaps would you investigate separately?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-3-6)

**You’re ready to continue when you can trace an experiment from assignment through logging to observed outcomes** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.4 · Bayesian Statistics](../04-bayesian-statistics/README.md#update-an-uncertain-success-rate). There you will update a simple prior distribution with binary observations.

<!-- learning-navigation: start 3.3.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 15 of 18 in this chapter**
> 📍 Course step 61 of 579 · Current lesson 3.3.6
>
> **[Next → 3.4 Update an uncertain success rate](../04-bayesian-statistics/README.md#update-an-uncertain-success-rate)**
>
> [← Previous · 3.3.5 Choose the randomization unit](05-design-a-randomized-experiment.md#choose-the-randomization-unit)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-6)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-6.png)

<!-- learning-navigation: end 3.3.6 bottom -->
