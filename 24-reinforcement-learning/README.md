<!-- node-id: 24; role: chapter -->
# Reinforcement Learning

**By the end of this unit, you can identify which action outcomes a historical contact table cannot show.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 24.1 | Topic | [Key Concepts](01-key-concepts/README.md#key-concepts) |
| 24.2 | Topic | [Mathematical Framework](02-mathematical-framework/README.md#mathematical-framework) |
| 24.3 | Topic | [Dynamic Programming (Known Model)](03-dynamic-programming-known-model/README.md#dynamic-programming-known-model) |
| 24.4 | Topic | [Model-Free Methods](04-model-free-methods/README.md#model-free-methods) |
| 24.5 | Topic | [Model-Based Methods](05-model-based-methods/README.md#model-based-methods) |
| 24.6 | Topic | [Advanced Topics (Optional)](06-advanced-topics-optional/README.md#advanced-topics-optional) |
| 24.7 | Topic | [Applications and Tools](07-applications-and-tools/README.md#applications-and-tools) |

[Companion files, figures and worked solutions](../docs/companion-files/24.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A policy chooses actions. A state describes the situation, and a reward is a numerical consequence assigned under a stated rule. [Revisit 3.1 · Probability Theory](../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Reinforcement Learning](#lesson-24-part-1) · [2. Work it out · Identify which action outcomes a historical contact table cannot show](#lesson-24-part-2) · [3. Model and app · Why does an observed channel outcome fail to tell you the effect of changing the channel?](#lesson-24-part-3) · [Practice and answers](#lesson-24-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 1 of 13 in this chapter**
> 📍 Course step 403 of 579 · Current chapter overview 24
>
> **[Next → 24.1 Key Concepts](01-key-concepts/README.md#key-concepts)**
>
> [← Previous · 23.8 Risks and Responsible Use](../23-generative-ai-and-foundation-models/08-risks-and-responsible-use/README.md#risks-and-responsible-use)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 24 top -->

</details>

<a id="lesson-24-part-1"></a>

<p class="lesson-band"><strong>Chapter 24 / Steps 1–3 · Reinforcement Learning</strong></p>

<a id="lesson-24-step-1"></a>

## 1. Introduction: build intuition

Suppose each contact decision could change what choices are available next week. A single subscription probability describes only part of that situation.

A customer was contacted by email and later subscribed. Where is the outcome for choosing phone instead?

<a id="lesson-24-step-2"></a>

## 2. What it is and why it matters

Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

**Chapter guide and learning sequence**

> [!NOTE]
> Use small, inspectable reward tables and a CPU simulator to distinguish a learned policy from the data used to score it.

- [24.1 Key Concepts](01-key-concepts/README.md)
- [24.2 Mathematical Framework](02-mathematical-framework/README.md)
- [24.3 Dynamic Programming (Known Model)](03-dynamic-programming-known-model/README.md)
- [24.4 Model-Free Methods](04-model-free-methods/README.md)
- [24.4.1 Value-Based Methods](04-model-free-methods/01-value-based-methods.md)
- [24.4.2 Policy-Based Methods (Policy Optimization)](04-model-free-methods/02-policy-based-methods-policy-optimization.md)
- [24.4.3 Actor–Critic Methods](04-model-free-methods/03-actor-critic-methods.md)
- [24.4.4 Verify a Tabular RL Experiment](04-model-free-methods/04-verify-a-tabular-rl-experiment.md)
- [24.5 Model-Based Methods](05-model-based-methods/README.md)
- [24.6 Advanced Topics (Optional)](06-advanced-topics-optional/README.md)
- [24.6.1 Evaluate a Policy From Logged Data](06-advanced-topics-optional/01-evaluate-a-policy-from-logged-data.md)
- [24.7 Applications and Tools](07-applications-and-tools/README.md)

[Train, freeze and evaluate a tabular agent](cart.py).

## Sources and review

[Gymnasium on termination and truncation](https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/).

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

<a id="lesson-24-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sequential decision model when actions affect later opportunities. A static call table contains only the action actually recorded for each opportunity.

Use sequential decision methods when an action changes future state or reward. A one-off supervised prediction may be sufficient otherwise.

A decision-maker might ask what would happen if a different channel had been chosen.

Inspect whether relevant combinations occur before judging behavior on them. A frozen model may return a score for a valid but unseen combination, without empirical evidence for how good that score is.

<a id="lesson-24-part-2"></a>

<p class="lesson-band"><strong>Chapter 24 / Steps 4–5 · Work it out · Identify which action outcomes a historical contact table cannot show</strong></p>

<a id="lesson-24-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |
| call-0-02-0 | 2 | phone | 0 |

The recorded channel describes what happened. It supplies no probability for how that contact choice was assigned.

![The zero cells identify input combinations absent from training](../assets/figures/pre-call/observed-inputs.png)

*The zero cells identify input combinations absent from training.*

<a id="lesson-24-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A customer received a call rather than an email. Use this case to identify which action outcomes a historical contact table cannot show.

**Worked reasoning.** The table records the result of that action. It cannot directly show what would have happened to that same customer under the other action.

**Work it through on paper.** Only one action and its subsequent outcome were observed for that opportunity. The unchosen action has no recorded outcome. A proposed policy needs additional assumptions or evidence before it can claim a benefit.

**Manual calculation or check.** Count training calls with one prior contact and email: 14. With one prior contact and phone: zero. A comparison of outcomes between these two observed groups has an empty denominator on the phone side.

From the course folder run `python projects/pre-call/course_cases.py support`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (support)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `count1_phone` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from collections import Counter
    pairs = Counter((r["prior_contacts"], r["channel"]) for r in train)
    print(pairs[1, "email"], pairs[1, "phone"])

<a id="lesson-24-part-3"></a>

<p class="lesson-band"><strong>Chapter 24 / Steps 6–7 · Model and app · Why does an observed channel outcome fail to tell you the effect of changing the channel?</strong></p>

<a id="lesson-24-step-6"></a>

## 6. Show how to apply the concept to a model

Inspect whether relevant combinations occur before judging behavior on them. A frozen model may return a score for a valid but unseen combination, without empirical evidence for how good that score is.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-step-7"></a>

## 7. Show the complete client-application-to-model flow

The log shows only the observed channel.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-24-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A decision-maker might ask what would happen if a different channel had been chosen. The log shows only the observed channel.

**Check your understanding.** Why does an observed channel outcome fail to tell you the effect of changing the channel?

**Try it.** The call table records one actual channel per opportunity. What is missing for directly comparing rewards from every possible channel choice?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-24)

**You’re ready to continue when you can identify which action outcomes a historical contact table cannot show** on the closing exercise and explain how you checked your answer.

**Next unit.** [24.1 · Key Concepts](01-key-concepts/README.md#key-concepts). There you will name a state, an action and a delayed reward for a toy policy.

<!-- learning-navigation: start 24 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 1 of 13 in this chapter**
> 📍 Course step 403 of 579 · Current chapter overview 24
>
> **[Next → 24.1 Key Concepts](01-key-concepts/README.md#key-concepts)**
>
> [← Previous · 23.8 Risks and Responsible Use](../23-generative-ai-and-foundation-models/08-risks-and-responsible-use/README.md#risks-and-responsible-use)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 24 bottom -->
