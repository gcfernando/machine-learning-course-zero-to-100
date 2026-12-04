<!-- node-id: 34.3.1; role: section -->
# Factorization and Inference

**By the end of this unit, you can factor a joint probability into a marginal and a conditional probability.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → [34.3 Probabilistic Graphical Models](README.md#probabilistic-graphical-models) → 34.3.1 Factorization and Inference

**Build on the parent lesson.** [34.3 · Probabilistic Graphical Models](README.md#probabilistic-graphical-models) introduces how to distinguish a graphical probability model from evidence of causation.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Factorization and Inference](#lesson-34-3-1-part-1) · [2. Work it out · Factor a joint probability into a marginal and a conditional probability](#lesson-34-3-1-part-2) · [3. Model and app · How can you identify the direction of conditioning from a numerical calculation?](#lesson-34-3-1-part-3) · [Practice and answers](#lesson-34-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 9 of 13 in this chapter**
> 📍 Course step 525 of 579 · Current lesson 34.3.1
>
> **[Next → 34.4 Predictive Uncertainty Methods](../04-predictive-uncertainty-methods/README.md#predictive-uncertainty-methods)**
>
> [← Previous · 34.3 Probabilistic Graphical Models](README.md#probabilistic-graphical-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-3-1)

<!-- learning-navigation: end 34.3.1 top -->

</details>

<a id="lesson-34-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 34.3.1 / Steps 1–3 · Factorization and Inference</strong></p>

<a id="lesson-34-3-1-step-1"></a>

## 1. Introduction: build intuition

If the chance of email is one half and the chance of yes given email is one quarter, the joint chance of email and yes is one eighth. Given an alert, what is the probability of heat?

Read the direction of conditioning from the denominator.

<a id="lesson-34-3-1-step-2"></a>

## 2. What it is and why it matters

An alert has probability 0.9 when hot and 0.1 when cool. Sum the hot-alert and cool-alert terms to eliminate the unobserved state from the evidence probability. Divide the hot-alert contribution by their sum. The two terms are also what direct enumeration produces.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Factor a joint distribution when conditional pieces simplify a calculation or make assumptions visible.

<a id="lesson-34-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 34.3.1 / Steps 4–5 · Work it out · Factor a joint probability into a marginal and a conditional probability</strong></p>

<a id="lesson-34-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Filtering to email leaves two events here, with different outcomes. Filtering to subscriptions leaves one phone and one email event.

**Miniature example.**

![prior = 0.2 gives 0.692.](../../assets/figures/34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/figures/34-3-1.png)

Follow the input into the calculation. Eliminating variables early saves repeated work. Message passing on a tree reuses these partial sums exactly.

<a id="lesson-34-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose half the calls are emails and one quarter of those emails lead to subscription. What share of all calls are positive emails?

**Worked reasoning.** Multiply one half by one quarter to get one eighth. The second fraction is conditional on email.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 34.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>prior</code> | <code>0.2</code> |
| Line 2 · <code>joint_hot</code> | <code>0.18</code> |
| Line 3 · <code>joint_cool</code> | <code>0.08</code> |
| Terminal · final line | <code>0.692</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/examples/34-3-1.py`. [Open the script](examples/34-3-1.py).

```python
prior = 0.2
joint_hot=prior*0.9
joint_cool=(1-prior)*0.1
print(round(joint_hot/(joint_hot+joint_cool),3))
```

Expected output

```text
0.692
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

<a id="lesson-34-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 34.3.1 / Steps 6–7 · Model and app · How can you identify the direction of conditioning from a numerical calculation?</strong></p>

<a id="lesson-34-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Read the direction of conditioning from the denominator. Email given subscription and subscription given email use the same numerator.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Email given subscription and subscription given email use the same numerator.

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

<a id="quiz-34-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `prior` to `0.5`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-3-1.md) · [Fresh retry](practice/34-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-34-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Read the direction of conditioning from the denominator. Email given subscription and subscription given email use the same numerator.

**Check your understanding.** How can you identify the direction of conditioning from a numerical calculation?

**Try it.** Write the joint probability of channel and outcome as a marginal and a conditional probability.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-3-1)

**You’re ready to continue when you can factor a joint probability into a marginal and a conditional probability** on the closing exercise and explain how you checked your answer.

**Next unit.** [34.4 · Predictive Uncertainty Methods](../04-predictive-uncertainty-methods/README.md#predictive-uncertainty-methods). There you will check what evidence supports an uncertainty estimate on an unfamiliar input.

<!-- learning-navigation: start 34.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 9 of 13 in this chapter**
> 📍 Course step 525 of 579 · Current lesson 34.3.1
>
> **[Next → 34.4 Predictive Uncertainty Methods](../04-predictive-uncertainty-methods/README.md#predictive-uncertainty-methods)**
>
> [← Previous · 34.3 Probabilistic Graphical Models](README.md#probabilistic-graphical-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-3-1)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/figures/34-3-1.png)

<!-- learning-navigation: end 34.3.1 bottom -->
