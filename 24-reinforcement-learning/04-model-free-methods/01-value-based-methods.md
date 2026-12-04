<!-- node-id: 24.4.1; role: section -->
# Value-Based Methods

**By the end of this unit, you can move an action value part of the way toward a learning target.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [24 Reinforcement Learning](../README.md#reinforcement-learning) → [24.4 Model-Free Methods](README.md#model-free-methods) → 24.4.1 Value-Based Methods

**Build on the parent lesson.** [24.4 · Model-Free Methods](README.md#model-free-methods) introduces how to update an action estimate from an observed transition.

**Before you start.** A policy chooses actions. A state describes the situation, and a reward is a numerical consequence assigned under a stated rule. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Value-Based Methods](#lesson-24-4-1-part-1) · [2. Work it out · Move an action value part of the way toward a learning target](#lesson-24-4-1-part-2) · [3. Model and app · How does a subscription probability differ from an action-value?](#lesson-24-4-1-part-3) · [Practice and answers](#lesson-24-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 6 of 13 in this chapter**
> 📍 Course step 408 of 579 · Current lesson 24.4.1
>
> **[Next → 24.4.2 Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization)**
>
> [← Previous · 24.4 Model-Free Methods](README.md#model-free-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-4-1)

<!-- learning-navigation: end 24.4.1 top -->

</details>

<a id="lesson-24-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 24.4.1 / Steps 1–3 · Value-Based Methods</strong></p>

<a id="lesson-24-4-1-step-1"></a>

## 1. Introduction: build intuition

Start at one with a target of five. How far does a Q value move on one transition?

An action-value estimates a future return under an action.

<a id="lesson-24-4-1-step-2"></a>

## 2. What it is and why it matters

Q-learning updates the chosen state-action value toward reward plus the best estimated discounted next value. Here the old estimate is two, learning rate one half, immediate reward one and discount one half. SARSA instead uses the next action actually selected by its policy.

**In the shared project.** Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

<a id="lesson-24-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sequential decision model when actions affect later opportunities. A static call table contains only the action actually recorded for each opportunity.

Estimate action values when the policy can select among actions by their expected return.

<a id="lesson-24-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 24.4.1 / Steps 4–5 · Work it out · Move an action value part of the way toward a learning target</strong></p>

<a id="lesson-24-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![best_next = 6 gives 3.0.](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-1.png)

Follow the input into the calculation. At an actual terminal transition, omit the next value. A time-limit truncation can require bootstrapping from the final observation.

<a id="lesson-24-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Start at one with a target of five. Use this case to move an action value part of the way toward a learning target.

**Worked reasoning.** A quarter-step closes one quarter of the gap of four. The updated value is two.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 24.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>best_next</code> | <code>6</code> |
| Line 2 · <code>old</code> | <code>2</code> |
| Line 3 · <code>target</code> | <code>4</code> |
| Terminal · final line | <code>3.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 24-reinforcement-learning/04-model-free-methods/examples/24-4-1.py`. [Open the script](examples/24-4-1.py).

```python
best_next = 6
old=2
target=1+0.5*best_next
print(old+0.5*(target-old))
```

Expected output

```text
3.0
```

**Q-functions.** Q(s,a) measures expected discounted return from an action in a state under a specified continuation policy. If Q(s,left)=2 and Q(s,right)=5, greedy action selection chooses right. Exploration can still choose left during training.

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-24-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 24.4.1 / Steps 6–7 · Model and app · How does a subscription probability differ from an action-value?</strong></p>

<a id="lesson-24-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

An action-value estimates a future return under an action. A subscription probability cannot become that return without a reward and dynamics.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A subscription probability cannot become that return without a reward and dynamics.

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

<a id="quiz-24-4-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `best_next` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-4-1.md) · [Fresh retry](practice/24-4-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-24-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An action-value estimates a future return under an action. A subscription probability cannot become that return without a reward and dynamics.

**Check your understanding.** How does a subscription probability differ from an action-value?

**Try it.** A toy action value is 2 and its learning target is 5. With update rate 0.2, find the new value.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-24-4-1)

**You’re ready to continue when you can move an action value part of the way toward a learning target** on the closing exercise and explain how you checked your answer.

**Next unit.** [24.4.2 · Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization). There you will predict the direction of a simple policy update after an unexpectedly good return.

<!-- learning-navigation: start 24.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 6 of 13 in this chapter**
> 📍 Course step 408 of 579 · Current lesson 24.4.1
>
> **[Next → 24.4.2 Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization)**
>
> [← Previous · 24.4 Model-Free Methods](README.md#model-free-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-4-1)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-1.png)

<!-- learning-navigation: end 24.4.1 bottom -->
