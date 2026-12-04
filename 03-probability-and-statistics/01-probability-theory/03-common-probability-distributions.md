<!-- node-id: 3.1.3; role: section -->
# Choose a count model

**By the end of this unit, you can choose a count distribution by asking how the opportunities arise.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.1 Probability Theory](README.md#count-possible-outcomes) → 3.1.3 Common Probability Distributions

**Build on the parent lesson.** [3.1 · Probability Theory](README.md#count-possible-outcomes) introduces how to calculate a probability from equally likely recorded events.

**Before you start.** A sample is the set of observations you have. A population is the larger group you want to say something about. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a count model](#lesson-3-1-3-part-1) · [2. Work it out · Choose a count distribution by asking how the opportunities arise](#lesson-3-1-3-part-2) · [3. Model and app · Can we model two calls to one customer as two independent coin tosses simply because their labels are binary?](#lesson-3-1-3-part-3) · [Practice and answers](#lesson-3-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 5 of 18 in this chapter**
> 📍 Course step 51 of 579 · Current lesson 3.1.3
>
> **[Next → 3.1.4 Compare individual outcomes with sample means](04-limit-theorems.md#compare-individual-outcomes-with-sample-means)**
>
> [← Previous · 3.1.2 Read a distribution as a table](02-random-variables.md#read-a-distribution-as-a-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1-3)

<!-- learning-navigation: end 3.1.3 top -->

</details>

<a id="lesson-3-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 3.1.3 / Steps 1–3 · Choose a count model</strong></p>

<a id="lesson-3-1-3-step-1"></a>

## 1. Introduction: build intuition

Can we model two calls to one customer as two independent coin tosses simply because their labels are binary?

A yes on one call is a binary event.

<a id="lesson-3-1-3-step-2"></a>

## 2. What it is and why it matters

A box contains three independently packed items. Each has a one-half chance of a red label. A single yes/no result is Bernoulli. Counting successes across three fixed trials gives a binomial model. List all eight equally likely sequences. Three have exactly two red labels. Counts of arrivals in a fixed interval need a different assumption: a Poisson model posits independent increments and a constant event rate in this simple setting.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use observed counts to describe the sample. Generalizing to new callers also requires a reason the sample represents them.

Choose a binomial model for successes in a fixed number of comparable trials. For arrivals in a fixed time, consider a rate model and check its assumptions.

<a id="lesson-3-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 3.1.3 / Steps 4–5 · Work it out · Choose a count distribution by asking how the opportunities arise</strong></p>

<a id="lesson-3-1-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Filtering to email leaves two events here, with different outcomes. Filtering to subscriptions leaves one phone and one email event.

<a id="lesson-3-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Is counting positives in a fixed batch the same as counting arrivals over an hour?

**Worked reasoning.** In the first setting the number of trials is fixed. In the second the total number of arrivals can vary.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>trials</code> | <code>[[0, 0, 0], [0, 0, 1], [0, 1, 0], [0, 1, 1], [1, 0, 0], [1, 0, 1], [1, 1, 0], [1, 1, 1]]</code> |
| Line 3 · <code>hits</code> | <code>3</code> |
| Terminal · final line | <code>0.375</code> |

</details>

**Run the miniature calculation.**

![Patterns with exactly two reds. 011; 101; 110. 3 qualifying patterns among 8 equally likely patterns](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-3.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1-3.py`. [Open the script](examples/3-1-3.py).

```python
from itertools import product
trials = list(product([0, 1], repeat=3))
hits = sum(sum(row)==2 for row in trials)
print(hits, len(trials))
print(hits / len(trials))
```

Expected output

```text
3 8
0.375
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

<a id="lesson-3-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 3.1.3 / Steps 6–7 · Model and app · Can we model two calls to one customer as two independent coin tosses simply because their labels are binary?</strong></p>

<a id="lesson-3-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

No. A binomial calculation additionally assumes independent trials with the specified success probability. Keep customer identity for evaluating that assumption.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A count of yes outcomes over several calls also needs assumptions about dependence.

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

<a id="quiz-3-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change to four items. Compute the chance of exactly two red labels. Explain when the binomial assumption could fail. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

3 qualifying patterns among 8 equally likely patterns Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1-3.md) · [Fresh retry](practice/3-1-3.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A yes on one call is a binary event. A count of yes outcomes over several calls also needs assumptions about dependence.

**Check your understanding.** Can we model two calls to one customer as two independent coin tosses simply because their labels are binary?

**Try it.** Which would use a fixed number of trials: subscriptions among ten calls, or the number of incoming calls in an hour?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-1-3)

**You’re ready to continue when you can choose a count distribution by asking how the opportunities arise** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.1.4 · Limit Theorems](04-limit-theorems.md#compare-individual-outcomes-with-sample-means). There you will distinguish one binary observation from an average of many observations.

<!-- learning-navigation: start 3.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 5 of 18 in this chapter**
> 📍 Course step 51 of 579 · Current lesson 3.1.3
>
> **[Next → 3.1.4 Compare individual outcomes with sample means](04-limit-theorems.md#compare-individual-outcomes-with-sample-means)**
>
> [← Previous · 3.1.2 Read a distribution as a table](02-random-variables.md#read-a-distribution-as-a-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1-3)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-3.png)

<!-- learning-navigation: end 3.1.3 bottom -->
