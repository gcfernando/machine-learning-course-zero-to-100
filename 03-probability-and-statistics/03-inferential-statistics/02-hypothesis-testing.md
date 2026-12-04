<!-- node-id: 3.3.2; role: section -->
# Check how surprising a result is

**By the end of this unit, you can calculate how surprising a small outcome pattern is under a stated hypothesis.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.3 Inferential Statistics](README.md#infer-from-a-sample) → 3.3.2 Hypothesis Testing

**Build on the parent lesson.** [3.3 · Inferential Statistics](README.md#infer-from-a-sample) introduces how to explain what uncertainty remains when a population rate is estimated from a sample.

**Before you start.** An estimate uses a sample to describe an unknown quantity. It would often change if you drew a new sample. [Revisit 3.1 · Probability Theory](../01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Check how surprising a result is](#lesson-3-3-2-part-1) · [2. Work it out · Calculate how surprising a small outcome pattern is under a stated hypothesis](#lesson-3-3-2-part-2) · [3. Model and app · Does a difference of two positives between channels prove that channel matters?](#lesson-3-3-2-part-3) · [Practice and answers](#lesson-3-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 11 of 18 in this chapter**
> 📍 Course step 57 of 579 · Current lesson 3.3.2
>
> **[Next → 3.3.3 Measure benefit and a guardrail](03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail)**
>
> [← Previous · 3.3.1 Correct an uneven sample](01-sampling-and-estimation.md#correct-an-uneven-sample)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-2)

<!-- learning-navigation: end 3.3.2 top -->

</details>

<a id="lesson-3-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 3.3.2 / Steps 1–3 · Check how surprising a result is</strong></p>

<a id="lesson-3-3-2-step-1"></a>

## 1. Introduction: build intuition

Assume independent calls each have a half chance of yes. Does a difference of two positives between channels prove that channel matters?

Set a null hypothesis and choose the randomization unit before computing a surprise probability.

<a id="lesson-3-3-2-step-2"></a>

## 2. What it is and why it matters

Prespecify a one-sided test of whether a packing step tends to help. In five independent matched pairs, all five new times beat the old times, with no ties. Under a null in which improvement and worsening signs are equally likely and independent, that happens once among 32 sign sequences. The p-value is the probability of a result at least this extreme under the null. The size of the time saving is a separate question.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sampling argument for uncertainty. If a group had no chance to enter the data, collecting representative records may matter more than a narrower interval.

Specify the null model and the surprising event before calculating a tail probability. Repeated customer calls can invalidate an independence assumption.

<a id="lesson-3-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 3.3.2 / Steps 4–5 · Work it out · Calculate how surprising a small outcome pattern is under a stated hypothesis</strong></p>

<a id="lesson-3-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The channel groups each contain a subscription and a non-subscription in this slice. Group size matters when comparing fractions.

<a id="lesson-3-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Assume independent calls each have a half chance of yes. Use this case to calculate how surprising a small outcome pattern is under a stated hypothesis.

**Worked reasoning.** Two yes outcomes in two calls have probability one half times one half, or one quarter. The independence assumption matters.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>n</code> | <code>5</code> |
| Line 3 · <code>improvements</code> | <code>5</code> |
| Line 4 · <code>p</code> | <code>0.03125</code> |
| Terminal · final line | <code>0.03125</code> |

</details>

**Run the miniature calculation.**

![Five pairwise comparisons. Better; Better; Better; Better; Better. One all-improved sequence among 32 possible sign sequences.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-2.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-2.py`. [Open the script](examples/3-3-2.py).

```python
from math import comb
n = 5
improvements = 5
p = sum(comb(n,k) for k in range(improvements,n+1))/2**n
print(p)
```

Expected output

```text
0.03125
```

<details markdown="1"><summary>Shared project comparison · groups</summary>

**Hand check on the call records.** On the full training cohort divide 15 subscriptions by 48 email calls and 13 by 48 phone calls. The rates are 31.25% and about 27.08%. The difference is about 4.17 percentage points.

From the course folder run `python projects/pre-call/course_cases.py groups`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (groups)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for channel in ("email", "phone"):
        rows = [r for r in train if r["channel"] == channel]
        positives = sum(r["subscribed_within_7d"] for r in rows)
        print(channel, positives, len(rows), positives / len(rows))

</details>

<a id="lesson-3-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 3.3.2 / Steps 6–7 · Model and app · Does a difference of two positives between channels prove that channel matters?</strong></p>

<a id="lesson-3-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

It is an observed difference. A test needs a defensible assignment or sampling model that respects the paired calls.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Set a null hypothesis and choose the randomization unit before computing a surprise probability.

The backend predicts for one call. Group rates belong in an evaluation report with denominators; the client should not label the current customer's outcome as a group fact.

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

<a id="quiz-3-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Four of five pairs improve. Compute the one-sided p-value and compare with a prespecified 0.05 threshold. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

One all-improved sequence among 32 possible sign sequences. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-2.md) · [Fresh retry](practice/3-3-2.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Set a null hypothesis and choose the randomization unit before computing a surprise probability.

**Check your understanding.** Does a difference of two positives between channels prove that channel matters?

**Try it.** Under an illustrative independent 50:50 model, how surprising is it to see four subscriptions in four calls?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-3-2)

**You’re ready to continue when you can calculate how surprising a small outcome pattern is under a stated hypothesis** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.3.3 · Experimentation and A/B Testing](03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail). There you will specify both a benefit and a possible harm before comparing two contact policies.

<!-- learning-navigation: start 3.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 11 of 18 in this chapter**
> 📍 Course step 57 of 579 · Current lesson 3.3.2
>
> **[Next → 3.3.3 Measure benefit and a guardrail](03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail)**
>
> [← Previous · 3.3.1 Correct an uneven sample](01-sampling-and-estimation.md#correct-an-uneven-sample)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-2)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-2.png)

<!-- learning-navigation: end 3.3.2 bottom -->
