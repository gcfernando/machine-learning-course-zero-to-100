<!-- node-id: 24.6; role: topic -->
# Advanced Topics (Optional)

**By the end of this unit, you can explain why a delayed reward is difficult to attribute to one action.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [24 Reinforcement Learning](../README.md#reinforcement-learning) → 24.6 Advanced Topics (Optional)

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 24.6.1 | Section | [Evaluate a Policy From Logged Data](01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data) |

**Build on the parent lesson.** [24 · Reinforcement Learning](../README.md#reinforcement-learning) introduces how to identify which action outcomes a historical contact table cannot show.

**Before you start.** A policy chooses actions. A state describes the situation, and a reward is a numerical consequence assigned under a stated rule. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Advanced Topics (Optional)](#lesson-24-6-part-1) · [2. Work it out · Explain why a delayed reward is difficult to attribute to one action](#lesson-24-6-part-2) · [3. Model and app · Can a larger bootstrap supply evidence for an unobserved action?](#lesson-24-6-part-3) · [Practice and answers](#lesson-24-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 11 of 13 in this chapter**
> 📍 Course step 413 of 579 · Current lesson 24.6
>
> **[Next → 24.6.1 Evaluate a Policy From Logged Data](01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data)**
>
> [← Previous · 24.5 Model-Based Methods](../05-model-based-methods/README.md#model-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-6)

<!-- learning-navigation: end 24.6 top -->

</details>

<a id="lesson-24-6-part-1"></a>

<p class="lesson-band"><strong>Topic 24.6 / Steps 1–3 · Advanced Topics (Optional)</strong></p>

<a id="lesson-24-6-step-1"></a>

## 1. Introduction: build intuition

If email today and a phone call tomorrow precede a subscription, a final reward alone does not say which action contributed how much. How much uncertainty remains about a rarely tried action?

More resamples can stabilize uncertainty calculations, but cannot create evidence for channels never tried at a given count.

<a id="lesson-24-6-step-2"></a>

## 2. What it is and why it matters

A bandit tracks the estimated value of each action. An exploration bonus can favor poorly measured actions. With fixed total trials t=20, the illustrative bonus sqrt(2 log(t)/n) falls as that action accumulates visits. Give unseen actions an explicit initialization rule.

**In the shared project.** Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

<a id="lesson-24-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sequential decision model when actions affect later opportunities. A static call table contains only the action actually recorded for each opportunity.

Examine horizon, action support and uncertainty before transferring a toy policy result to a real sequence.

<a id="lesson-24-6-part-2"></a>

<p class="lesson-band"><strong>Topic 24.6 / Steps 4–5 · Work it out · Explain why a delayed reward is difficult to attribute to one action</strong></p>

<a id="lesson-24-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

**Miniature example.**

![visits = 2 gives 1.731.](../../assets/figures/24-reinforcement-learning/06-advanced-topics-optional/figures/24-6.png)

Follow the input into the calculation. A bonus encourages exploration in the model. In an application evaluate whether exploratory actions are acceptable before experimenting.

<a id="lesson-24-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Email today and a phone call tomorrow precede a subscription. Which contact earned the reward?

**Worked reasoning.** The final outcome alone cannot separate their contributions. You need a design or assumptions that account for the sequence.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 24.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>visits</code> | <code>2</code> |
| Terminal · final line | <code>1.731</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 24-reinforcement-learning/06-advanced-topics-optional/examples/24-6.py`. [Open the script](examples/24-6.py).

```python
visits = 2
import math
print(round(math.sqrt(2*math.log(20)/visits),3))
```

Expected output

```text
1.731
```

<details markdown="1"><summary>Shared project comparison · uncertainty</summary>

**Hand check on the call records.** Draw 48 training customers with replacement, including both calls whenever a customer is picked. A draw still contains 96 events. Repeat 1,000 times with seed 42 and take the middle 95% of the resulting rates; the endpoints round to 0.2289 and 0.3646.

From the course folder run `python projects/pre-call/course_cases.py uncertainty`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (uncertainty)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    sample = run(["uncertainty"])["uncertainty"]
    print(sample["customers"], sample["resamples"], sample["percentile_interval"])

</details>

<a id="lesson-24-6-part-3"></a>

<p class="lesson-band"><strong>Topic 24.6 / Steps 6–7 · Model and app · Can a larger bootstrap supply evidence for an unobserved action?</strong></p>

<a id="lesson-24-6-step-6"></a>

## 6. Show how to apply the concept to a model

More resamples can stabilize uncertainty calculations, but cannot create evidence for channels never tried at a given count.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

More resamples can stabilize uncertainty calculations, but cannot create evidence for channels never tried at a given count.

The displayed number is a single calibrated estimate. The separate resampling interval measures uncertainty about a group rate and has no field in this response.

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

<a id="quiz-24-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `visits` to `8`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-6.md) · [Fresh retry](practice/24-6.md). Move on when you can justify your output on a new case.

- [24.6.1 Evaluate a Policy From Logged Data](01-evaluate-a-policy-from-logged-data.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-24-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** More resamples can stabilize uncertainty calculations, but cannot create evidence for channels never tried at a given count.

**Check your understanding.** Can a larger bootstrap supply evidence for an unobserved action?

**Try it.** Why can a long-horizon outcome complicate attribution of reward to a single contact action?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-24-6)

**You’re ready to continue when you can explain why a delayed reward is difficult to attribute to one action** on the closing exercise and explain how you checked your answer.

**Next unit.** [24.6.1 · Evaluate a Policy From Logged Data](01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data). There you will calculate an action’s importance weight and check for missing support.

<!-- learning-navigation: start 24.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 11 of 13 in this chapter**
> 📍 Course step 413 of 579 · Current lesson 24.6
>
> **[Next → 24.6.1 Evaluate a Policy From Logged Data](01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data)**
>
> [← Previous · 24.5 Model-Based Methods](../05-model-based-methods/README.md#model-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-6)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/06-advanced-topics-optional/figures/24-6.png)

<!-- learning-navigation: end 24.6 bottom -->
