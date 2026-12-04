<!-- node-id: 3.3.5; role: section -->
# Choose the randomization unit

**By the end of this unit, you can choose a randomization unit that keeps linked calls under one policy.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.3 Inferential Statistics](README.md#infer-from-a-sample) → 3.3.5 Design a Randomized Experiment

**Build on the parent lesson.** [3.3 · Inferential Statistics](README.md#infer-from-a-sample) introduces how to explain what uncertainty remains when a population rate is estimated from a sample.

**Before you start.** An estimate uses a sample to describe an unknown quantity. It would often change if you drew a new sample. [Revisit 3.1 · Probability Theory](../01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Choose the randomization unit](#lesson-3-3-5-part-1) · [2. Work it out · Choose a randomization unit that keeps linked calls under one policy](#lesson-3-3-5-part-2) · [3. Model and app · Why should these two email events be assigned together in a customer-level experiment?](#lesson-3-3-5-part-3) · [Practice and answers](#lesson-3-3-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 14 of 18 in this chapter**
> 📍 Course step 60 of 579 · Current lesson 3.3.5
>
> **[Next → 3.3.6 Find where experiment records disappear](06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear)**
>
> [← Previous · 3.3.4 Check what interval coverage means](04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-3-5)

<!-- learning-navigation: end 3.3.5 top -->

</details>

<a id="lesson-3-3-5-part-1"></a>

<p class="lesson-band"><strong>Section 3.3.5 / Steps 1–3 · Choose the randomization unit</strong></p>

<a id="lesson-3-3-5-step-1"></a>

## 1. Introduction: build intuition

What if a person’s first call changes their response to a second call?

Randomize by customer when an earlier contact could affect a later opportunity for that customer.

<a id="lesson-3-3-5-step-2"></a>

## 2. What it is and why it matters

A new routing rule affects the entire van. Randomizing parcels within a van would mix the two treatments. Randomize vans and count independent units at the van level. Suppose two vans under each treatment carry 5 and 15 parcels. Forty parcels produce four randomized units. Fix the time horizon, minimum useful improvement, safety guardrail and stopping date before outcomes arrive.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-3-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sampling argument for uncertainty. If a group had no chance to enter the data, collecting representative records may matter more than a narrower interval.

Randomize the customer when one contact can affect the next. Randomizing opportunities separately assumes that such carryover is negligible.

<a id="lesson-3-3-5-part-2"></a>

<p class="lesson-band"><strong>Section 3.3.5 / Steps 4–5 · Work it out · Choose a randomization unit that keeps linked calls under one policy</strong></p>

<a id="lesson-3-3-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

<a id="lesson-3-3-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** What if a person’s first call changes their response to a second call?

**Worked reasoning.** Assign that person to a policy once so their calls do not mix the two treatments.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.3.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>loads</code> | <code>[[5, 15], [5, 15]]</code> |
| Terminal · final line | <code>40 parcels</code> |

</details>

**Run the miniature calculation.**

![Vans assigned to the two treatments. A: van 1 (5); A: van 2 (15); B: van 3 (5); B: van 4 (15). Parentheses show parcels; only four vans received assignments.](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-5.png)

From the course folder, run `python 03-probability-and-statistics/03-inferential-statistics/examples/3-3-5.py`. [Open the script](examples/3-3-5.py).

```python
loads = [[5, 15], [5, 15]]
print(sum(len(arm) for arm in loads), 'vans')
print(sum(sum(arm) for arm in loads), 'parcels')
```

Expected output

```text
4 vans
40 parcels
```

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

<a id="lesson-3-3-5-part-3"></a>

<p class="lesson-band"><strong>Section 3.3.5 / Steps 6–7 · Model and app · Why should these two email events be assigned together in a customer-level experiment?</strong></p>

<a id="lesson-3-3-5-step-6"></a>

## 6. Show how to apply the concept to a model

Different arms for the same customer allow one intervention to affect the other outcome. Assignment and uncertainty should respect the same unit.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-3-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Randomize by customer when an earlier contact could affect a later opportunity for that customer.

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

<a id="quiz-3-3-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A four-depot experiment has 50 drivers per depot and assigns treatment by depot. Report the independent assignment count and one interference risk. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Parentheses show parcels; only four vans received assignments. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-3-5.md) · [Fresh retry](practice/3-3-5.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-3-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Randomize by customer when an earlier contact could affect a later opportunity for that customer.

**Check your understanding.** Why should these two email events be assigned together in a customer-level experiment?

**Try it.** Each customer can receive two calls. How would you assign a contact policy if the first call can affect the second?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-3-5)

**You’re ready to continue when you can choose a randomization unit that keeps linked calls under one policy** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.3.6 · Check That an A/B Test Ran as Planned](06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear). There you will trace an experiment from assignment through logging to observed outcomes.

<!-- learning-navigation: start 3.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 14 of 18 in this chapter**
> 📍 Course step 60 of 579 · Current lesson 3.3.5
>
> **[Next → 3.3.6 Find where experiment records disappear](06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear)**
>
> [← Previous · 3.3.4 Check what interval coverage means](04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-3-5)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/03-inferential-statistics/figures/3-3-5.png)

<!-- learning-navigation: end 3.3.5 bottom -->
