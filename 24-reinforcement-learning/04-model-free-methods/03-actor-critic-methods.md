<!-- node-id: 24.4.3; role: section -->
# Actor–Critic Methods

**By the end of this unit, you can distinguish the actor’s choice from the critic’s assessment.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [24 Reinforcement Learning](../README.md#reinforcement-learning) → [24.4 Model-Free Methods](README.md#model-free-methods) → 24.4.3 Actor–Critic Methods

**Build on the parent lesson.** [24.4 · Model-Free Methods](README.md#model-free-methods) introduces how to update an action estimate from an observed transition.

**Before you start.** A policy chooses actions. A state describes the situation, and a reward is a numerical consequence assigned under a stated rule. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Actor–Critic Methods](#lesson-24-4-3-part-1) · [2. Work it out · Distinguish the actor’s choice from the critic’s assessment](#lesson-24-4-3-part-2) · [3. Model and app · Which two roles need distinct training evidence in an actor–critic model?](#lesson-24-4-3-part-3) · [Practice and answers](#lesson-24-4-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 8 of 13 in this chapter**
> 📍 Course step 410 of 579 · Current lesson 24.4.3
>
> **[Next → 24.4.4 Verify a Tabular RL Experiment](04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment)**
>
> [← Previous · 24.4.2 Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-4-3)

<!-- learning-navigation: end 24.4.3 top -->

</details>

<a id="lesson-24-4-3-part-1"></a>

<p class="lesson-band"><strong>Section 24.4.3 / Steps 1–3 · Actor–Critic Methods</strong></p>

<a id="lesson-24-4-3-step-1"></a>

## 1. Introduction: build intuition

In a toy contact decision the actor selects an action. What does the critic tell the actor?

An actor proposes an action while a critic estimates its return.

<a id="lesson-24-4-3-step-2"></a>

## 2. What it is and why it matters

A critic estimates state value. A one-step temporal-difference residual compares observed reward plus discounted successor value with the current prediction. An actor can use this as a noisy advantage estimate. Both function estimates change during learning.

**In the shared project.** Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

<a id="lesson-24-4-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sequential decision model when actions affect later opportunities. A static call table contains only the action actually recorded for each opportunity.

Use a critic to estimate value when a policy update needs a less variable advantage signal.

<a id="lesson-24-4-3-part-2"></a>

<p class="lesson-band"><strong>Section 24.4.3 / Steps 4–5 · Work it out · Distinguish the actor’s choice from the critic’s assessment</strong></p>

<a id="lesson-24-4-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The four labels include two zeros and two ones. A shared probability guess incurs different errors on those outcomes.

![Four outcomes trace the error as the constant probability changes](../../assets/figures/pre-call/four-call-loss.png)

*Four outcomes trace the error as the constant probability changes.*

**Miniature example.**

![reward = 2 gives 1.0.](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-3.png)

Follow the input into the calculation. A zero residual on this transition says the current prediction matched its one-step target. It does not certify optimality.

<a id="lesson-24-4-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** In a toy contact decision the actor selects an action. Use this case to distinguish the actor’s choice from the critic’s assessment.

**Worked reasoning.** The critic estimates how promising the state or action is. Its assessment provides a learning signal to the actor.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 24.4.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>reward</code> | <code>2</code> |
| Line 2 · <code>current</code> | <code>2</code> |
| Line 3 · <code>next_value</code> | <code>2</code> |
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 24-reinforcement-learning/04-model-free-methods/examples/24-4-3.py`. [Open the script](examples/24-4-3.py).

```python
reward = 2
current=2
next_value=2
print(reward+0.5*next_value-current)
```

Expected output

```text
1.0
```

<details markdown="1"><summary>Shared project comparison · loss</summary>

**Hand check on the call records.** Start at 0.25. For the two ones the squared error is 0.5625 each; for the zeros it is 0.0625 each. The mean is 0.3125. A step of 0.25 against slope −0.5 raises the guess to 0.375 and lowers the mean to 0.265625.

From the course folder run `python projects/pre-call/course_cases.py loss`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (loss)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `after` = `0.265625`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [r["subscribed_within_7d"] for r in train[:4]]
    for guess in (0.25, 0.375, 0.5):
        error = sum((guess - flag) ** 2 for flag in flags) / len(flags)
        print(guess, error)

</details>

<a id="lesson-24-4-3-part-3"></a>

<p class="lesson-band"><strong>Section 24.4.3 / Steps 6–7 · Model and app · Which two roles need distinct training evidence in an actor–critic model?</strong></p>

<a id="lesson-24-4-3-step-6"></a>

## 6. Show how to apply the concept to a model

The actor needs a signal about how proposed actions change expected return; the critic needs evidence about rewards and subsequent states. The binary subscription label on the observed channel alone supplies neither comparison.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-4-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Probability prediction loss alone cannot train both roles from these observations.

Training updates happen offline. Pressing the prediction button computes a forward score with fixed parameters and does not compute a new gradient.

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

<a id="quiz-24-4-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `reward` to `-1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-4-3.md) · [Fresh retry](practice/24-4-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-24-4-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An actor proposes an action while a critic estimates its return. Probability prediction loss alone cannot train both roles from these observations.

**Check your understanding.** Which two roles need distinct training evidence in an actor–critic model?

**Try it.** What are the distinct roles of actor and critic in a contact-policy miniature?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-24-4-3)

**You’re ready to continue when you can distinguish the actor’s choice from the critic’s assessment** on the closing exercise and explain how you checked your answer.

**Next unit.** [24.4.4 · Verify a Tabular RL Experiment](04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment). There you will separate checking an update rule from assessing a learned policy.

<!-- learning-navigation: start 24.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 8 of 13 in this chapter**
> 📍 Course step 410 of 579 · Current lesson 24.4.3
>
> **[Next → 24.4.4 Verify a Tabular RL Experiment](04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment)**
>
> [← Previous · 24.4.2 Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-4-3)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-3.png)

<!-- learning-navigation: end 24.4.3 bottom -->
