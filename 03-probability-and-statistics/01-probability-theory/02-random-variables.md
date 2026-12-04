<!-- node-id: 3.1.2; role: section -->
# Read a distribution as a table

**By the end of this unit, you can construct a probability table for a binary outcome and check its total.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.1 Probability Theory](README.md#count-possible-outcomes) → 3.1.2 Random Variables

**Build on the parent lesson.** [3.1 · Probability Theory](README.md#count-possible-outcomes) introduces how to calculate a probability from equally likely recorded events.

**Before you start.** A sample is the set of observations you have. A population is the larger group you want to say something about. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Read a distribution as a table](#lesson-3-1-2-part-1) · [2. Work it out · Construct a probability table for a binary outcome and check its total](#lesson-3-1-2-part-2) · [3. Model and app · Where does the probability mass go for the four outcomes?](#lesson-3-1-2-part-3) · [Practice and answers](#lesson-3-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 4 of 18 in this chapter**
> 📍 Course step 50 of 579 · Current lesson 3.1.2
>
> **[Next → 3.1.3 Choose a count model](03-common-probability-distributions.md#choose-a-count-model)**
>
> [← Previous · 3.1.1 Reverse a conditional probability](01-fundamentals.md#reverse-a-conditional-probability)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-1-2)

<!-- learning-navigation: end 3.1.2 top -->

</details>

<a id="lesson-3-1-2-part-1"></a>

<p class="lesson-band"><strong>Section 3.1.2 / Steps 1–3 · Read a distribution as a table</strong></p>

<a id="lesson-3-1-2-step-1"></a>

## 1. Introduction: build intuition

For outcomes yes, no, no, the two probabilities are one third and two thirds. Where does the probability mass go for the four outcomes?

Represent the recorded yes/no outcome with a table of probability mass before attempting a continuous density.

<a id="lesson-3-1-2-step-2"></a>

## 2. What it is and why it matters

Four equally likely shifts receive 0, 0, 1 or 3 orders. A random variable assigns the shift its numerical count. The probability mass at zero is two quarters. The cumulative probability at one includes zero and one: three quarters. The expected count is one. Squared deviations from one are 1, 1, 0 and 4, averaging 1.5 orders squared. For a continuous waiting time, probability comes from an interval's area under a density curve.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use observed counts to describe the sample. Generalizing to new callers also requires a reason the sample represents them.

A probability table suits discrete outcomes such as subscription. For a continuous measurement, choose intervals or a density with stated units.

<a id="lesson-3-1-2-part-2"></a>

<p class="lesson-band"><strong>Section 3.1.2 / Steps 4–5 · Work it out · Construct a probability table for a binary outcome and check its total</strong></p>

<a id="lesson-3-1-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Two subscriptions appear among four opportunities, and the same customer contributes two rows.

<a id="lesson-3-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For outcomes yes, no, no, the two probabilities are one third and two thirds. Use this case to construct a probability table for a binary outcome and check its total.

**Worked reasoning.** Their sum is one because the two categories exhaust the possibilities.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.1.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>counts</code> | <code>[0, 0, 1, 3]</code> |
| Line 2 · <code>average</code> | <code>1</code> |
| Terminal · final line | <code>1.5</code> |

</details>

**Run the miniature calculation.**

![One count per shift. 0; 0; 1; 3. Three of the four counts are at most 1.](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-2.png)

From the course folder, run `python 03-probability-and-statistics/01-probability-theory/examples/3-1-2.py`. [Open the script](examples/3-1-2.py).

```python
counts = [0, 0, 1, 3]
average = sum(counts) / len(counts)
print(average)
print(sum(x <= 1 for x in counts) / len(counts))
print(sum((x-average)**2 for x in counts) / len(counts))
```

Expected output

```text
1.0
0.75
1.5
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

<a id="lesson-3-1-2-part-3"></a>

<p class="lesson-band"><strong>Section 3.1.2 / Steps 6–7 · Model and app · Where does the probability mass go for the four outcomes?</strong></p>

<a id="lesson-3-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

Two calls give mass 0.5 to yes and two give mass 0.5 to no. Adding the two masses gives one.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Represent the recorded yes/no outcome with a table of probability mass before attempting a continuous density.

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

<a id="quiz-3-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use 0, 1, 1, 2. Report the mean, probability at one, cumulative probability through one and variance. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Three of the four counts are at most 1. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-1-2.md) · [Fresh retry](practice/3-1-2.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Represent the recorded yes/no outcome with a table of probability mass before attempting a continuous density.

**Check your understanding.** Where does the probability mass go for the four outcomes?

**Try it.** For the first four outcomes make a probability table with rows for zero and one. How can you check it?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-1-2)

**You’re ready to continue when you can construct a probability table for a binary outcome and check its total** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.1.3 · Common Probability Distributions](03-common-probability-distributions.md#choose-a-count-model). There you will choose a count distribution by asking how the opportunities arise.

<!-- learning-navigation: start 3.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 4 of 18 in this chapter**
> 📍 Course step 50 of 579 · Current lesson 3.1.2
>
> **[Next → 3.1.3 Choose a count model](03-common-probability-distributions.md#choose-a-count-model)**
>
> [← Previous · 3.1.1 Reverse a conditional probability](01-fundamentals.md#reverse-a-conditional-probability)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-1-2)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/01-probability-theory/figures/3-1-2.png)

<!-- learning-navigation: end 3.1.2 bottom -->
