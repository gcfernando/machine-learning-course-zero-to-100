<!-- node-id: 3.1.1; role: section -->
# Reverse a conditional probability

**By the end of this unit, you can choose the denominator that matches the condition in a probability question.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.1 Probability Theory](README.md#count-possible-outcomes) → 3.1.1 Fundamentals

**Build on the parent lesson.** [3.1 · Probability Theory](README.md#count-possible-outcomes) introduces how to calculate a probability from equally likely recorded events.

**Before you start.** A sample is the set of observations you have. A population is the larger group you want to say something about. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Reverse a conditional probability](#lesson-3-1-1-part-1) · [2. Work it out · Choose the denominator that matches the condition in a probability question](#lesson-3-1-1-part-2) · [3. Model and app · Of 28 positives, 15 were emails. Is 15/28 the chance an email succeeds?](#lesson-3-1-1-part-3) · [Practice and answers](#lesson-3-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 3 of 18 in this chapter**
> 📍 Course step 49 of 579 · Current lesson 3.1.1
>
> **[Next → 3.1.2 Read a distribution as a table](02-random-variables.md#read-a-distribution-as-a-table)**
>
> [← Previous · 3.1 Count possible outcomes](README.md#count-possible-outcomes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1-1)

<!-- learning-navigation: end 3.1.1 top -->

</details>

<a id="lesson-3-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 3.1.1 / Steps 1–3 · Reverse a conditional probability</strong></p>

<a id="lesson-3-1-1-step-1"></a>

## 1. Introduction: build intuition

Three positives occur among six phone calls. Of 28 positives, 15 were emails. Is 15/28 the chance an email succeeds?

Reverse a condition by rebuilding its denominator.

<a id="lesson-3-1-1-step-2"></a>

## 2. What it is and why it matters

Twenty batches contain two damaged ones. Both damaged batches trigger an alarm, as do three intact batches. Among the five alarmed batches, only two are damaged. The probability of an alarm given damage is one. The probability of damage given an alarm is two fifths. Bayes' rule changes which population you divide by. Independent events keep the same probability after conditioning; conditional independence requires that property inside each stated group.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use observed counts to describe the sample. Generalizing to new callers also requires a reason the sample represents them.

Use a conditional probability whenever the question starts with a known fact about a caller. Decide which calls belong in the denominator first.

<a id="lesson-3-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 3.1.1 / Steps 4–5 · Work it out · Choose the denominator that matches the condition in a probability question</strong></p>

<a id="lesson-3-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Filtering to email leaves two events here, with different outcomes. Filtering to subscriptions leaves one phone and one email event.

<a id="lesson-3-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Three positives occur among six phone calls. Use this case to choose the denominator that matches the condition in a probability question.

**Worked reasoning.** What is the positive fraction given phone? Use six phone calls as the denominator, even if the table also contains email.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>damaged</code> | <code>2</code> |
| Line 2 · <code>false_alarms</code> | <code>3</code> |
| Terminal · final line | <code>0.4</code> |

</details>

**Run the miniature calculation.**

![Follow the alarmed batches. 2 damaged; 3 intact. Among the 5 alarms, 2 batches are damaged.](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-1.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1-1.py`. [Open the script](examples/3-1-1.py).

```python
damaged = 2
false_alarms = 3
print(damaged / 20)
print(damaged / (damaged + false_alarms))
```

Expected output

```text
0.1
0.4
```

<details markdown="1"><summary>Shared project comparison · conditional</summary>

**Hand check on the call records.** In the entire training group, 15 of 48 emails led to a subscription. The fraction is 15/48 = 0.3125. Among all 28 subscriptions, the fraction from email is 15/28 ≈ 0.536.

From the course folder run `python projects/pre-call/course_cases.py conditional`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (conditional)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `positive_given_email` = `0.3125`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    email = [r for r in train if r["channel"] == "email"]
    positive = [r for r in train if r["subscribed_within_7d"] == 1]
    both = sum(r["subscribed_within_7d"] for r in email)
    print(both / len(email), both / len(positive))

</details>

<a id="lesson-3-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 3.1.1 / Steps 6–7 · Model and app · Of 28 positives, 15 were emails. Is 15/28 the chance an email succeeds?</strong></p>

<a id="lesson-3-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

It is the email share among positives. The pre-call question for an email uses 15 of 48 emails, or 31.25%.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A filter on channel and a filter on outcome select different populations.

Selecting email changes a model input. The answer is the estimate for this count and channel, not the fraction of subscribers who happened to use email.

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

<a id="quiz-3-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Out of 40 batches, four are damaged, three of those alarm and six intact batches alarm. What share of alarms signal damage? How many damaged batches escaped detection? Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Among the 5 alarms, 2 batches are damaged. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1-1.md) · [Fresh retry](practice/3-1-1.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Reverse a condition by rebuilding its denominator. A filter on channel and a filter on outcome select different populations.

**Check your understanding.** Of 28 positives, 15 were emails. Is 15/28 the chance an email succeeds?

**Try it.** Imagine ten email opportunities, two with a subscription. There are five subscriptions across all channels. Calculate both conditional fractions.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-1-1)

**You’re ready to continue when you can choose the denominator that matches the condition in a probability question** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.1.2 · Random Variables](02-random-variables.md#read-a-distribution-as-a-table). There you will construct a probability table for a binary outcome and check its total.

<!-- learning-navigation: start 3.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 3 of 18 in this chapter**
> 📍 Course step 49 of 579 · Current lesson 3.1.1
>
> **[Next → 3.1.2 Read a distribution as a table](02-random-variables.md#read-a-distribution-as-a-table)**
>
> [← Previous · 3.1 Count possible outcomes](README.md#count-possible-outcomes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1-1)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-1.png)

<!-- learning-navigation: end 3.1.1 bottom -->
