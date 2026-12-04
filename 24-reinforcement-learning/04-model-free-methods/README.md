<!-- node-id: 24.4; role: topic -->
# Model-Free Methods

**By the end of this unit, you can update an action estimate from an observed transition.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [24 Reinforcement Learning](../README.md#reinforcement-learning) → 24.4 Model-Free Methods

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 24.4.1 | Section | [Value-Based Methods](01-value-based-methods.md#value-based-methods) |
| 24.4.2 | Section | [Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization) |
| 24.4.3 | Section | [Actor–Critic Methods](03-actor-critic-methods.md#actorcritic-methods) |
| 24.4.4 | Section | [Verify a Tabular RL Experiment](04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment) |

**Build on the parent lesson.** [24 · Reinforcement Learning](../README.md#reinforcement-learning) introduces how to identify which action outcomes a historical contact table cannot show.

**Before you start.** A policy chooses actions. A state describes the situation, and a reward is a numerical consequence assigned under a stated rule. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Model-Free Methods](#lesson-24-4-part-1) · [2. Work it out · Update an action estimate from an observed transition](#lesson-24-4-part-2) · [3. Model and app · How can incomplete action coverage limit model-free learning?](#lesson-24-4-part-3) · [Practice and answers](#lesson-24-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 5 of 13 in this chapter**
> 📍 Course step 407 of 579 · Current lesson 24.4
>
> **[Next → 24.4.1 Value-Based Methods](01-value-based-methods.md#value-based-methods)**
>
> [← Previous · 24.3 Dynamic Programming (Known Model)](../03-dynamic-programming-known-model/README.md#dynamic-programming-known-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-4)

<!-- learning-navigation: end 24.4 top -->

</details>

<a id="lesson-24-4-part-1"></a>

<p class="lesson-band"><strong>Topic 24.4 / Steps 1–3 · Model-Free Methods</strong></p>

<a id="lesson-24-4-step-1"></a>

## 1. Introduction: build intuition

Record the state, chosen action, reward and next state from one step. What can we estimate from complete episodes?

Learning from experience still requires evidence of the actions tried.

<a id="lesson-24-4-step-2"></a>

## 2. What it is and why it matters

Monte Carlo evaluation averages sampled returns from episodes that visited the state under the policy of interest. Temporal-difference learning can update earlier by using a value estimate at the next step. A policy change can alter the return distribution.

**In the shared project.** Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

<a id="lesson-24-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sequential decision model when actions affect later opportunities. A static call table contains only the action actually recorded for each opportunity.

Use model-free learning when sampled experience is available in place of a trusted transition table.

<a id="lesson-24-4-part-2"></a>

<p class="lesson-band"><strong>Topic 24.4 / Steps 4–5 · Work it out · Update an action estimate from an observed transition</strong></p>

<a id="lesson-24-4-step-4"></a>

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

![returns = [2, 4, 0] gives 2.0.](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4.png)

Follow the input into the calculation. Track the number of episodes along with the mean. One lucky trajectory can otherwise give a misleading impression.

<a id="lesson-24-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Record the state, chosen action, reward and next state from one step. Use this case to update an action estimate from an observed transition.

**Worked reasoning.** These observations can form a learning target even when no complete transition table is known.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 24.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>returns</code> | <code>[2, 4, 0]</code> |
| Terminal · final line | <code>2.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 24-reinforcement-learning/04-model-free-methods/examples/24-4.py`. [Open the script](examples/24-4.py).

```python
returns = [2, 4, 0]
print(sum(returns)/len(returns))
```

Expected output

```text
2.0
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

<a id="lesson-24-4-part-3"></a>

<p class="lesson-band"><strong>Topic 24.4 / Steps 6–7 · Model and app · How can incomplete action coverage limit model-free learning?</strong></p>

<a id="lesson-24-4-step-6"></a>

## 6. Show how to apply the concept to a model

Learning from experience still requires evidence of the actions tried. No observed phone examples at one contact leave a coverage gap.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

No observed phone examples at one contact leave a coverage gap.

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

<a id="quiz-24-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `returns` to `[1, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-4.md) · [Fresh retry](practice/24-4.md). Move on when you can justify your output on a new case.

- [24.4.1 Value-Based Methods](01-value-based-methods.md)
- [24.4.2 Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md)
- [24.4.3 Actor–Critic Methods](03-actor-critic-methods.md)
- [24.4.4 Verify a Tabular RL Experiment](04-verify-a-tabular-rl-experiment.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-24-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Learning from experience still requires evidence of the actions tried. No observed phone examples at one contact leave a coverage gap.

**Check your understanding.** How can incomplete action coverage limit model-free learning?

**Try it.** How can a model-free update use one observed contact trajectory without a table of transition probabilities?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-24-4)

**You’re ready to continue when you can update an action estimate from an observed transition** on the closing exercise and explain how you checked your answer.

**Next unit.** [24.4.1 · Value-Based Methods](01-value-based-methods.md#value-based-methods). There you will move an action value part of the way toward a learning target.

<!-- learning-navigation: start 24.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 5 of 13 in this chapter**
> 📍 Course step 407 of 579 · Current lesson 24.4
>
> **[Next → 24.4.1 Value-Based Methods](01-value-based-methods.md#value-based-methods)**
>
> [← Previous · 24.3 Dynamic Programming (Known Model)](../03-dynamic-programming-known-model/README.md#dynamic-programming-known-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-4)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4.png)

<!-- learning-navigation: end 24.4 bottom -->
