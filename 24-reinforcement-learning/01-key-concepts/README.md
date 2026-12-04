<!-- node-id: 24.1; role: topic -->
# Key Concepts

**By the end of this unit, you can name a state, an action and a delayed reward for a toy policy.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [24 Reinforcement Learning](../README.md#reinforcement-learning) → 24.1 Key Concepts

**Build on the parent lesson.** [24 · Reinforcement Learning](../README.md#reinforcement-learning) introduces how to identify which action outcomes a historical contact table cannot show.

**Before you start.** A policy chooses actions. A state describes the situation, and a reward is a numerical consequence assigned under a stated rule. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Key Concepts](#lesson-24-1-part-1) · [2. Work it out · Name a state, an action and a delayed reward for a toy policy](#lesson-24-1-part-2) · [3. Model and app · How does the demo's retrospective utility differ from an intervention reward?](#lesson-24-1-part-3) · [Practice and answers](#lesson-24-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 2 of 13 in this chapter**
> 📍 Course step 404 of 579 · Current lesson 24.1
>
> **[Next → 24.2 Mathematical Framework](../02-mathematical-framework/README.md#mathematical-framework)**
>
> [← Previous · 24 Reinforcement Learning](../README.md#reinforcement-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-1)

<!-- learning-navigation: end 24.1 top -->

</details>

<a id="lesson-24-1-part-1"></a>

<p class="lesson-band"><strong>Topic 24.1 / Steps 1–3 · Key Concepts</strong></p>

<a id="lesson-24-1-step-1"></a>

## 1. Introduction: build intuition

Before a call, prior contact count can describe part of the state. Should a cart take an immediate reward or wait for a larger one?

Define the action and reward explicitly.

<a id="lesson-24-1-step-2"></a>

## 2. What it is and why it matters

The agent observes a state, chooses an action and receives a reward and next state. A policy maps states to actions. A short route gives two points now. A detour gives zero now and five at the next step. Discount future rewards by gamma.

**In the shared project.** Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

<a id="lesson-24-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sequential decision model when actions affect later opportunities. A static call table contains only the action actually recorded for each opportunity.

Specify states, actions, transitions, rewards and timing before simulating a policy.

<a id="lesson-24-1-part-2"></a>

<p class="lesson-band"><strong>Topic 24.1 / Steps 4–5 · Work it out · Name a state, an action and a delayed reward for a toy policy</strong></p>

<a id="lesson-24-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![gamma = 0.9 gives 4.5 vs 2.](../../assets/figures/24-reinforcement-learning/01-key-concepts/figures/24-1.png)

Follow the input into the calculation. The preferred action depends on the objective. Equal discounted returns require a declared tie rule.

<a id="lesson-24-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Before a call, prior contact count can describe part of the state. Use this case to name a state, an action and a delayed reward for a toy policy.

**Worked reasoning.** Contact or skip can be actions. A later observed subscription can contribute to a reward under a declared rule.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 24.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>gamma</code> | <code>0.9</code> |
| Terminal · final line | <code>4.5 vs 2</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 24-reinforcement-learning/01-key-concepts/examples/24-1.py`. [Open the script](examples/24-1.py).

```python
gamma = 0.9
print(5*gamma,'vs',2)
```

Expected output

```text
4.5 vs 2
```

**Agents.** The agent chooses actions. The environment returns the next observation and reward. In the cart exercise, “move on” is a choice and the resulting new station is supplied by the simulator.

**Observations.** Two distinct hidden states may yield the same observation. If a cart senses only station number, it cannot distinguish a blocked track from a clear track until additional information arrives.

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-24-1-part-3"></a>

<p class="lesson-band"><strong>Topic 24.1 / Steps 6–7 · Model and app · How does the demo&#x27;s retrospective utility differ from an intervention reward?</strong></p>

<a id="lesson-24-1-step-6"></a>

## 6. Show how to apply the concept to a model

Define the action and reward explicitly. This course's retrospective contact utility is a scoring rule, not evidence that the action changed behavior.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

This course's retrospective contact utility is a scoring rule, not evidence that the action changed behavior.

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

<a id="quiz-24-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `gamma` to `0.2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-1.md) · [Fresh retry](practice/24-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-24-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Define the action and reward explicitly. This course's retrospective contact utility is a scoring rule, not evidence that the action changed behavior.

**Check your understanding.** How does the demo's retrospective utility differ from an intervention reward?

**Try it.** In a miniature contact policy, identify a possible state, action and delayed reward.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-24-1)

**You’re ready to continue when you can name a state, an action and a delayed reward for a toy policy** on the closing exercise and explain how you checked your answer.

**Next unit.** [24.2 · Mathematical Framework](../02-mathematical-framework/README.md#mathematical-framework). There you will calculate a discounted return from a short reward sequence.

<!-- learning-navigation: start 24.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 2 of 13 in this chapter**
> 📍 Course step 404 of 579 · Current lesson 24.1
>
> **[Next → 24.2 Mathematical Framework](../02-mathematical-framework/README.md#mathematical-framework)**
>
> [← Previous · 24 Reinforcement Learning](../README.md#reinforcement-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-1)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/01-key-concepts/figures/24-1.png)

<!-- learning-navigation: end 24.1 bottom -->
