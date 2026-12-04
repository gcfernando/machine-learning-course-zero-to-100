<!-- node-id: 3.3.1; role: section -->
# Correct an uneven sample

**By the end of this unit, you can calculate a population estimate using declared group weights.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.3 Inferential Statistics](README.md#infer-from-a-sample) → 3.3.1 Sampling and Estimation

**Build on the parent lesson.** [3.3 · Inferential Statistics](README.md#infer-from-a-sample) introduces how to explain what uncertainty remains when a population rate is estimated from a sample.

**Before you start.** An estimate uses a sample to describe an unknown quantity. It would often change if you drew a new sample. [Revisit 3.1 · Probability Theory](../01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Correct an uneven sample](#lesson-3-3-1-part-1) · [2. Work it out · Calculate a population estimate using declared group weights](#lesson-3-3-1-part-2) · [3. Model and app · If three quarters of future calls were emails, what weighted estimate would these rates give?](#lesson-3-3-1-part-3) · [Practice and answers](#lesson-3-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 10 of 18 in this chapter**
> 📍 Course step 56 of 579 · Current lesson 3.3.1
>
> **[Next → 3.3.2 Check how surprising a result is](02-hypothesis-testing.md#check-how-surprising-a-result-is)**
>
> [← Previous · 3.3 Infer from a sample](README.md#infer-from-a-sample)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-1)

<!-- learning-navigation: end 3.3.1 top -->

</details>

<a id="lesson-3-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 3.3.1 / Steps 1–3 · Correct an uneven sample</strong></p>

<a id="lesson-3-3-1-step-1"></a>

## 1. Introduction: build intuition

If two groups have rates of zero and one half and are equally common, the weighted rate is one quarter. If three quarters of future calls were emails, what weighted estimate would these rates give?

Weight channel-specific estimates by a justified target mix when the sampled mix differs from the intended population.

<a id="lesson-3-3-1-step-2"></a>

## 2. What it is and why it matters

One out of four inspected weekday trips and three out of four weekend trips run late. Half the sample is weekend traffic. In the actual schedule only one fifth is weekend traffic. Estimate the late fraction within each group, then weight by the target schedule. This works when each inspected group represents its target group and both target groups have sampled trips.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sampling argument for uncertainty. If a group had no chance to enter the data, collecting representative records may matter more than a narrower interval.

Weight a sample when its inclusion process or target group proportions are known. Extreme weights reduce the effective amount of evidence.

<a id="lesson-3-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 3.3.1 / Steps 4–5 · Work it out · Calculate a population estimate using declared group weights</strong></p>

<a id="lesson-3-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The channel groups each contain a subscription and a non-subscription in this slice. Group size matters when comparing fractions.

<a id="lesson-3-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If two groups have rates of zero and one half and are equally common, the weighted rate is one quarter. Use this case to calculate a population estimate using declared group weights.

**Worked reasoning.** Changing how common each group is changes that combined estimate.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>rates</code> | <code>[0.25, 0.75]</code> |
| Line 2 · <code>weights</code> | <code>[0.8, 0.2]</code> |
| Terminal · final line | <code>0.35</code> |

</details>

**Run the miniature calculation.**

![Weights for the target schedule. Weekday: 80%; Weekend: 20%. Multiply each target share by its own estimated late fraction.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-1.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-1.py`. [Open the script](examples/3-3-1.py).

```python
rates = [1/4, 3/4]
weights = [0.8, 0.2]
print(sum(rates)/2)
print(round(sum(r*w for r,w in zip(rates,weights)), 2))
```

Expected output

```text
0.5
0.35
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

<a id="lesson-3-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 3.3.1 / Steps 6–7 · Model and app · If three quarters of future calls were emails, what weighted estimate would these rates give?</strong></p>

<a id="lesson-3-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

The hypothetical mix gives 0.75 × 15/48 + 0.25 × 13/48 ≈ 30.21%. This assumes the within-channel rates transfer.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Weight channel-specific estimates by a justified target mix when the sampled mix differs from the intended population.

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

<a id="quiz-3-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use a target schedule with 60% weekdays and 40% weekends. Calculate its predicted late fraction. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Multiply each target share by its own estimated late fraction. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-1.md) · [Fresh retry](practice/3-3-1.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Weight channel-specific estimates by a justified target mix when the sampled mix differs from the intended population.

**Check your understanding.** If three quarters of future calls were emails, what weighted estimate would these rates give?

**Try it.** Imagine equally many sampled phone and email calls but deployment is 75% email. Weight the illustrative rates 0.2 for phone and 0.4 for email.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-3-1)

**You’re ready to continue when you can calculate a population estimate using declared group weights** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.3.2 · Hypothesis Testing](02-hypothesis-testing.md#check-how-surprising-a-result-is). There you will calculate how surprising a small outcome pattern is under a stated hypothesis.

<!-- learning-navigation: start 3.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 10 of 18 in this chapter**
> 📍 Course step 56 of 579 · Current lesson 3.3.1
>
> **[Next → 3.3.2 Check how surprising a result is](02-hypothesis-testing.md#check-how-surprising-a-result-is)**
>
> [← Previous · 3.3 Infer from a sample](README.md#infer-from-a-sample)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-1)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-1.png)

<!-- learning-navigation: end 3.3.1 bottom -->
