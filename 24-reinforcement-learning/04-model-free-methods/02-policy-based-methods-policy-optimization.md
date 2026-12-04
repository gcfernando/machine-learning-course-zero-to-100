<!-- node-id: 24.4.2; role: section -->
# Policy-Based Methods (Policy Optimization)
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [24 Reinforcement Learning](../README.md#reinforcement-learning) → [24.4 Model-Free Methods](README.md#model-free-methods) → 24.4.2 Policy-Based Methods (Policy Optimization)

<!-- unit-reading-map -->

**In this unit**

[1. Policy-Based Methods (Policy Optimization)](#lesson-24-4-2-part-1) · [2. Policy-Based Methods (Policy Optimization)](#lesson-24-4-2-part-2) · [3. Which missing field prevents a direct policy-gradient calculation from these logs?](#lesson-24-4-2-part-3) · [Practice and answers](#lesson-24-4-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 7 of 13 in this chapter**
> 📍 Course step 409 of 579 · Current lesson 24.4.2
>
> **[Next → 24.4.3 Actor–Critic Methods](03-actor-critic-methods.md#actorcritic-methods)**
>
> [← Previous · 24.4.1 Value-Based Methods](01-value-based-methods.md#value-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-4-2)

<!-- learning-navigation: end 24.4.2 top -->

</details>

<a id="lesson-24-4-2-part-1"></a>

<p class="lesson-band"><strong>Section 24.4.2 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-24-4-2-step-1"></a>

## 1. Introduction: build intuition

How does a positive advantage affect a sampled action?

A policy-gradient estimate needs the probability of the sampled action. In the worked program, start with <code>advantage</code> at <code>2</code>. Follow that value to the result in step 5.

<a id="lesson-24-4-2-step-2"></a>

## 2. What it is and why it matters

A binary policy selects action one with probability p. For its logit parameter the derivative of log p for the selected action one equals 1-p. Multiplying by the advantage estimates a policy-gradient ascent direction. Here p is one half.

**In the shared project.** Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

<a id="lesson-24-4-2-step-3"></a>

## 3. When and where to use it

Optimize a policy directly when its action distribution is the object to learn.

<a id="lesson-24-4-2-part-2"></a>

<p class="lesson-band"><strong>Section 24.4.2 / Steps 4–5 · Policy-Based Methods (Policy Optimization)</strong></p>

<a id="lesson-24-4-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |
| call-0-02-0 | 2 | phone | 0 |

The recorded channel describes what happened. It supplies no probability for how that contact choice was assigned.

![The zero cells identify input combinations absent from training](../../assets/figures/pre-call/observed-inputs.png)

*The zero cells identify input combinations absent from training.*

**Miniature example.**

![advantage = 2 gives 1.0.](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-2.png)

Follow the input into the calculation. The update changes a parameter, not the action probability directly. A negative advantage reduces the selected action's logit.

<a id="lesson-24-4-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 24.4.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>advantage</code> | <code>2</code> |
| Terminal · final line | <code>1.0</code> |

**Run the miniature calculation.**

From the course folder run `python 24-reinforcement-learning/04-model-free-methods/examples/24-4-2.py`. [Open the script](examples/24-4-2.py).

```python
advantage = 2
print((1-0.5)*advantage)
```

Expected output

```text
1.0
```

<details markdown="1"><summary>Shared project comparison · support</summary>

**Hand check on the call records.** Count training calls with one prior contact and email: 14. With one prior contact and phone: zero. A comparison of outcomes between these two observed groups has an empty denominator on the phone side.

From the course folder run `python projects/pre-call/course_cases.py support`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (support)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `count1_phone` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from collections import Counter
    pairs = Counter((r["prior_contacts"], r["channel"]) for r in train)
    print(pairs[1, "email"], pairs[1, "phone"])

</details>

<a id="lesson-24-4-2-part-3"></a>

<p class="lesson-band"><strong>Section 24.4.2 / Steps 6–7 · Which missing field prevents a direct policy-gradient calculation from these logs?</strong></p>

<a id="lesson-24-4-2-step-6"></a>

## 6. Show how to apply the concept to a model

A policy-gradient estimate needs the probability of the sampled action. The pre-call table does not log those selection probabilities.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-4-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The pre-call table does not log those selection probabilities.

A valid input can lie in an unobserved part of the training table. An unknown-channel warning checks the name only and cannot certify support for every count-channel combination.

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

<a id="quiz-24-4-2"></a>

## Practical quiz

> [!TIP]
> Change `advantage` to `-1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-4-2.md) · [Fresh retry](practice/24-4-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-24-4-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A policy-gradient estimate needs the probability of the sampled action. The pre-call table does not log those selection probabilities.

**Check your understanding.** Which missing field prevents a direct policy-gradient calculation from these logs?

**Try it.** A sampled action produces a better return than its baseline. In a simple policy-gradient update, what happens to that action’s relative probability?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-24-4-2)

**Continue.** [24.4.3 · Actor–Critic Methods](03-actor-critic-methods.md#actorcritic-methods). An actor proposes an action while a critic estimates its return. Probability prediction loss alone cannot train both roles from these observations.

<!-- learning-navigation: start 24.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 7 of 13 in this chapter**
> 📍 Course step 409 of 579 · Current lesson 24.4.2
>
> **[Next → 24.4.3 Actor–Critic Methods](03-actor-critic-methods.md#actorcritic-methods)**
>
> [← Previous · 24.4.1 Value-Based Methods](01-value-based-methods.md#value-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-4-2)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-2.png)

<!-- learning-navigation: end 24.4.2 bottom -->
