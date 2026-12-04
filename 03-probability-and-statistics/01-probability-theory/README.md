<!-- node-id: 3.1; role: topic -->
# Count possible outcomes

**By the end of this unit, you can calculate a probability from equally likely recorded events.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → 3.1 Probability Theory

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 3.1.1 | Section | [Reverse a conditional probability](01-fundamentals.md#reverse-a-conditional-probability) |
| 3.1.2 | Section | [Read a distribution as a table](02-random-variables.md#read-a-distribution-as-a-table) |
| 3.1.3 | Section | [Choose a count model](03-common-probability-distributions.md#choose-a-count-model) |
| 3.1.4 | Section | [Compare individual outcomes with sample means](04-limit-theorems.md#compare-individual-outcomes-with-sample-means) |
| 3.1.5 | Section | [Average within and across routes](05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes) |

**Build on the parent lesson.** [3 · Probability and Statistics](../README.md#probability-and-statistics) introduces how to distinguish a fraction observed in a few calls from a prediction for future calls.

**Before you start.** A sample is the set of observations you have. A population is the larger group you want to say something about. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Count possible outcomes](#lesson-3-1-part-1) · [2. Work it out · Calculate a probability from equally likely recorded events](#lesson-3-1-part-2) · [3. Model and app · What changes if you draw a customer and examine only their first call?](#lesson-3-1-part-3) · [Practice and answers](#lesson-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 2 of 18 in this chapter**
> 📍 Course step 48 of 579 · Current lesson 3.1
>
> **[Next → 3.1.1 Reverse a conditional probability](01-fundamentals.md#reverse-a-conditional-probability)**
>
> [← Previous · 3 Probability and statistics](../README.md#probability-and-statistics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1)

<!-- learning-navigation: end 3.1 top -->

</details>

<a id="lesson-3-1-part-1"></a>

<p class="lesson-band"><strong>Topic 3.1 / Steps 1–3 · Count possible outcomes</strong></p>

<a id="lesson-3-1-step-1"></a>

## 1. Introduction: build intuition

If exactly one of four equally likely call IDs is circled, what is the chance of selecting it?

Count equally weighted opportunities when the question concerns a random call.

<a id="lesson-3-1-step-2"></a>

## 2. What it is and why it matters

Circle both A tickets. Two of four tickets qualify. The probability is two divided by four. Counting distinct letters instead would silently change the experiment.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use observed counts to describe the sample. Generalizing to new callers also requires a reason the sample represents them.

Count outcomes directly when each eligible call has the same chance of selection. Use weights when some calls are sampled more often.

<a id="lesson-3-1-part-2"></a>

<p class="lesson-band"><strong>Topic 3.1 / Steps 4–5 · Work it out · Calculate a probability from equally likely recorded events</strong></p>

<a id="lesson-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Two subscriptions appear among four opportunities, and the same customer contributes two rows.

<a id="lesson-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If exactly one of four equally likely call IDs is circled, what is the chance of selecting it?

**Worked reasoning.** Count one favorable ID and four possible IDs, giving one quarter.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>tickets</code> | <code>[&#x27;A&#x27;, &#x27;A&#x27;, &#x27;B&#x27;, &#x27;C&#x27;]</code> |
| Line 2 · <code>favorable</code> | <code>2</code> |
| Terminal · final line | <code>0.5</code> |

</details>

**Run the miniature calculation.**

![Tickets drawn with equal chance. A; A; B; C. 2 tickets marked A / 4 tickets in the bowl](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1.py`. [Open the script](examples/3-1.py).

```python
tickets = ['A', 'A', 'B', 'C']
favorable = tickets.count('A')
print(favorable, len(tickets))
print(favorable / len(tickets))
```

Expected output

```text
2 4
0.5
```

<details markdown="1"><summary>Shared project comparison · frequency</summary>

**Hand check on the call records.** Add the outcome flags: 1 + 0 + 0 + 1 = 2. Divide by four calls to get 0.5. Extending the same count to all training calls gives 28/96, about 0.292.

From the course folder run `python projects/pre-call/course_cases.py frequency`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (frequency)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `share` = `0.5`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [row["subscribed_within_7d"] for row in train[:4]]
    print(sum(flags), len(flags), sum(flags) / len(flags))

</details>

<a id="lesson-3-1-part-3"></a>

<p class="lesson-band"><strong>Topic 3.1 / Steps 6–7 · Model and app · What changes if you draw a customer and examine only their first call?</strong></p>

<a id="lesson-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

You have changed the sampling rule. State which opportunities can enter the denominator before comparing the answer with a model probability.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Count equally weighted opportunities when the question concerns a random call.

The displayed estimate is for the entered count and channel. To show a sample proportion instead you would need to define which historical calls belong in its denominator.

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

<a id="quiz-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use A, B, B, B and C. Find the chance of B and explain the denominator. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

2 tickets marked A / 4 tickets in the bowl Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1.md) · [Fresh retry](practice/3-1.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Count equally weighted opportunities when the question concerns a random call.

**Check your understanding.** What changes if you draw a customer and examine only their first call?

**Try it.** Pick one of the first four call IDs uniformly. What is the chance that its recorded outcome is zero?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-1)

**You’re ready to continue when you can calculate a probability from equally likely recorded events** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.1.1 · Fundamentals](01-fundamentals.md#reverse-a-conditional-probability). There you will choose the denominator that matches the condition in a probability question.

<!-- learning-navigation: start 3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 2 of 18 in this chapter**
> 📍 Course step 48 of 579 · Current lesson 3.1
>
> **[Next → 3.1.1 Reverse a conditional probability](01-fundamentals.md#reverse-a-conditional-probability)**
>
> [← Previous · 3 Probability and statistics](../README.md#probability-and-statistics)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1.png)

<!-- learning-navigation: end 3.1 bottom -->
