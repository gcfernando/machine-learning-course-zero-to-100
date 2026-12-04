<!-- node-id: 3.3.3; role: section -->
# Measure benefit and a guardrail

**By the end of this unit, you can specify both a benefit and a possible harm before comparing two contact policies.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.3 Inferential Statistics](README.md#infer-from-a-sample) → 3.3.3 Experimentation and A/B Testing

**Build on the parent lesson.** [3.3 · Inferential Statistics](README.md#infer-from-a-sample) introduces how to explain what uncertainty remains when a population rate is estimated from a sample.

**Before you start.** An estimate uses a sample to describe an unknown quantity. It would often change if you drew a new sample. [Revisit 3.1 · Probability Theory](../01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Measure benefit and a guardrail](#lesson-3-3-3-part-1) · [2. Work it out · Specify both a benefit and a possible harm before comparing two contact policies](#lesson-3-3-3-part-2) · [3. Model and app · Which guardrail would expose a policy that contacts everyone?](#lesson-3-3-3-part-3) · [Practice and answers](#lesson-3-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 12 of 18 in this chapter**
> 📍 Course step 58 of 579 · Current lesson 3.3.3
>
> **[Next → 3.3.4 Check what interval coverage means](04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means)**
>
> [← Previous · 3.3.2 Check how surprising a result is](02-hypothesis-testing.md#check-how-surprising-a-result-is)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-3)

<!-- learning-navigation: end 3.3.3 top -->

</details>

<a id="lesson-3-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 3.3.3 / Steps 1–3 · Measure benefit and a guardrail</strong></p>

<a id="lesson-3-3-3-step-1"></a>

## 1. Introduction: build intuition

Which guardrail would expose a policy that contacts everyone?

Use a benefit measure together with a cost limit when evaluating a policy for contacting people.

<a id="lesson-3-3-3-step-2"></a>

## 2. What it is and why it matters

Suppose 100 customers are assigned to each version of a checkout page. Thirty finish in A and 35 in B. That is a five-percentage-point increase. A separate guardrail tracks complaints. With two complaints in A and six in B, the observed guardrail worsens by four points. Consider uncertainty and the agreed guardrail limit before shipping.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sampling argument for uncertainty. If a group had no chance to enter the data, collecting representative records may matter more than a narrower interval.

Choose a primary benefit and a guardrail before a trial. One favorable outcome cannot identify a harmful side effect in another measure.

<a id="lesson-3-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 3.3.3 / Steps 4–5 · Work it out · Specify both a benefit and a possible harm before comparing two contact policies</strong></p>

<a id="lesson-3-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

<a id="lesson-3-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose one policy raises subscriptions while doubling unwanted calls. Use this case to specify both a benefit and a possible harm before comparing two contact policies.

**Worked reasoning.** Counting only subscriptions would hide the second change. Define a unit and a denominator for each measure.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.3.3.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>completion 5 percentage points</code> |
| Terminal · final line | <code>complaints 4 percentage points</code> |

</details>

**Run the miniature calculation.**

![Outcomes per 100 assigned customers. A: 30 finish; B: 35 finish; A: 2 complain; B: 6 complain. Completion and complaints both rise. Interpret the signs separately.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-3.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-3.py`. [Open the script](examples/3-3-3.py).

```python
for name,a,b in [('completion',30,35),('complaints',2,6)]:
    print(name, round(100*(b/100-a/100)), 'percentage points')
```

Expected output

```text
completion 5 percentage points
complaints 4 percentage points
```

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-3-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 3.3.3 / Steps 6–7 · Model and app · Which guardrail would expose a policy that contacts everyone?</strong></p>

<a id="lesson-3-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

Report contacts per eligible opportunity. It is 96/96 on the final group even though only 29 outcomes were positive.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use a benefit measure together with a cost limit when evaluating a policy for contacting people.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="quiz-3-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> With 200 per group, completions are 80 and 90. Complaints are four in each. Compute both changes. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Completion and complaints both rise. Interpret the signs separately. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-3.md) · [Fresh retry](practice/3-3-3.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use a benefit measure together with a cost limit when evaluating a policy for contacting people.

**Check your understanding.** Which guardrail would expose a policy that contacts everyone?

**Try it.** A trial has more subscriptions and more unwanted calls. Name one benefit metric and one guardrail with their denominators.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-3-3)

**You’re ready to continue when you can specify both a benefit and a possible harm before comparing two contact policies** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.3.4 · Sampling Distributions, Intervals and Resampling](04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means). There you will check an interval procedure by counting how often it covers a known value.

<!-- learning-navigation: start 3.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 12 of 18 in this chapter**
> 📍 Course step 58 of 579 · Current lesson 3.3.3
>
> **[Next → 3.3.4 Check what interval coverage means](04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means)**
>
> [← Previous · 3.3.2 Check how surprising a result is](02-hypothesis-testing.md#check-how-surprising-a-result-is)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-3)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-3.png)

<!-- learning-navigation: end 3.3.3 bottom -->
