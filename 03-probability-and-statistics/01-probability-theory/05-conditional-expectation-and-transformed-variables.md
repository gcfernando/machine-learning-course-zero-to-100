<!-- node-id: 3.1.5; role: section -->
# Average within and across routes
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.1 Probability Theory](README.md#count-possible-outcomes) → 3.1.5 Conditional Expectation and Transformed Variables

<!-- unit-reading-map -->

**In this unit**

[1. Average within and across routes](#lesson-3-1-5-part-1) · [2. Average within and across routes](#lesson-3-1-5-part-2) · [3. How do 15 email positives and 13 phone positives give the overall rate?](#lesson-3-1-5-part-3) · [Practice and answers](#lesson-3-1-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.1.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 7 of 18 in this chapter**
> 📍 Course step 53 of 579 · Current lesson 3.1.5
>
> **[Next → 3.2 Choose a summary that fits the question](../02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question)**
>
> [← Previous · 3.1.4 Compare individual outcomes with sample means](04-limit-theorems.md#compare-individual-outcomes-with-sample-means)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1-5)

<!-- learning-navigation: end 3.1.5 top -->

</details>

<a id="lesson-3-1-5-part-1"></a>

<p class="lesson-band"><strong>Section 3.1.5 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-3-1-5-step-1"></a>

## 1. Introduction: build intuition

How do 15 email positives and 13 phone positives give the overall rate?

Combine conditional averages using the share of calls in each channel. In the worked program, start with <code>groups</code> at <code>[[2, 4], [6, 8]]</code>. Follow that value to the result in step 5.

<a id="lesson-3-1-5-step-2"></a>

## 2. What it is and why it matters

Two local trips take two and four minutes. Two express trips take six and eight. Within each route type, estimate the expected time by averaging: three or seven. Both groups are equally common, giving an overall mean of five. Each group's within variance is one. The variance of the two group means is four. Their sum recovers total variance five.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-1-5-step-3"></a>

## 3. When and where to use it

Pool counts when the aim is the average opportunity. Average group rates with explicit weights when the intended mix of channels differs.

<a id="lesson-3-1-5-part-2"></a>

<p class="lesson-band"><strong>Section 3.1.5 / Steps 4–5 · Average within and across routes</strong></p>

<a id="lesson-3-1-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The channel groups each contain a subscription and a non-subscription in this slice. Group size matters when comparing fractions.

<a id="lesson-3-1-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 3.1.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>groups</code> | <code>[[2, 4], [6, 8]]</code> |
| Line 3 · <code>centers</code> | <code>[3, 7]</code> |
| Terminal · final line | <code>5</code> |

**Run the miniature calculation.**

![Route and time in minutes. Local: 2, 4; Express: 6, 8. Within-route means are 3 and 7 minutes.](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-5.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1-5.py`. [Open the script](examples/3-1-5.py).

```python
from statistics import mean, pvariance
groups = [[2, 4], [6, 8]]
centers = [mean(g) for g in groups]
print(centers, mean(centers))
print(mean(pvariance(g) for g in groups) + pvariance(centers))
```

Expected output

```text
[3, 7] 5
5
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

<a id="lesson-3-1-5-part-3"></a>

<p class="lesson-band"><strong>Section 3.1.5 / Steps 6–7 · How do 15 email positives and 13 phone positives give the overall rate?</strong></p>

<a id="lesson-3-1-5-step-6"></a>

## 6. Show how to apply the concept to a model

Weight 15/48 and 13/48 by one half each. The result is 28/96, the fraction used by the training baseline.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-1-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

A raw average of group rates works here because group sizes match.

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

<a id="quiz-3-1-5"></a>

## Practical quiz

> [!TIP]
> Replace the express times with 8 and 10. Report mean and both variance contributions. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Within-route means are 3 and 7 minutes. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1-5.md) · [Fresh retry](practice/3-1-5.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-1-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Combine conditional averages using the share of calls in each channel. A raw average of group rates works here because group sizes match.

**Check your understanding.** How do 15 email positives and 13 phone positives give the overall rate?

**Try it.** In an illustrative sample, one of two phone calls and two of eight emails lead to subscription. Find the overall fraction.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-1-5)

**Continue.** [3.2 · Choose a summary that fits the question](../02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question). Choose a summary only after deciding how to represent an unrecorded count. The median requires ordered observed values.

<!-- learning-navigation: start 3.1.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 7 of 18 in this chapter**
> 📍 Course step 53 of 579 · Current lesson 3.1.5
>
> **[Next → 3.2 Choose a summary that fits the question](../02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question)**
>
> [← Previous · 3.1.4 Compare individual outcomes with sample means](04-limit-theorems.md#compare-individual-outcomes-with-sample-means)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1-5)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-5.png)

<!-- learning-navigation: end 3.1.5 bottom -->
