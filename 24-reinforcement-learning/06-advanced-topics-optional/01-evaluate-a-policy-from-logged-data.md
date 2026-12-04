<!-- node-id: 24.6.1; role: section -->
# Evaluate a Policy From Logged Data

**By the end of this unit, you can calculate an action’s importance weight and check for missing support.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [24 Reinforcement Learning](../README.md#reinforcement-learning) → [24.6 Advanced Topics (Optional)](README.md#advanced-topics-optional) → 24.6.1 Evaluate a Policy From Logged Data

**Build on the parent lesson.** [24.6 · Advanced Topics (Optional)](README.md#advanced-topics-optional) introduces how to explain why a delayed reward is difficult to attribute to one action.

**Before you start.** A policy chooses actions. A state describes the situation, and a reward is a numerical consequence assigned under a stated rule. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Evaluate a Policy From Logged Data](#lesson-24-6-1-part-1) · [2. Work it out · Calculate an action’s importance weight and check for missing support](#lesson-24-6-1-part-2) · [3. Model and app · What two requirements does this log fail for the proposed off-policy comparison?](#lesson-24-6-1-part-3) · [Practice and answers](#lesson-24-6-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 12 of 13 in this chapter**
> 📍 Course step 414 of 579 · Current lesson 24.6.1
>
> **[Next → 24.7 Applications and Tools](../07-applications-and-tools/README.md#applications-and-tools)**
>
> [← Previous · 24.6 Advanced Topics (Optional)](README.md#advanced-topics-optional)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-6-1)

<!-- learning-navigation: end 24.6.1 top -->

</details>

<a id="lesson-24-6-1-part-1"></a>

<p class="lesson-band"><strong>Section 24.6.1 / Steps 1–3 · Evaluate a Policy From Logged Data</strong></p>

<a id="lesson-24-6-1-step-1"></a>

## 1. Introduction: build intuition

Divide candidate action probability by logging probability. Can a logged action support an alternative policy?

Off-policy evaluation needs logged action propensities and adequate overlap.

<a id="lesson-24-6-1-step-2"></a>

## 2. What it is and why it matters

For a contextual bandit event, divide the target policy's probability of the logged action by its logging probability. A zero logging probability for a target-supported action violates overlap. Small denominators yield high variance. Sequential policies may require products of ratios across trajectories.

**In the shared project.** Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

<a id="lesson-24-6-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sequential decision model when actions affect later opportunities. A static call table contains only the action actually recorded for each opportunity.

Use logged-policy comparisons only where the logging process and action support are known.

<a id="lesson-24-6-1-part-2"></a>

<p class="lesson-band"><strong>Section 24.6.1 / Steps 4–5 · Work it out · Calculate an action’s importance weight and check for missing support</strong></p>

<a id="lesson-24-6-1-step-4"></a>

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

![logged_probability = 0.5 gives 1.0.](../../assets/figures/24-reinforcement-learning/06-advanced-topics-optional/figures/24-6-1.png)

Follow the input into the calculation. Estimate policy value by weighting observed rewards. Record action probabilities at decision time and inspect support and weight tails.

<a id="lesson-24-6-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Divide candidate action probability by logging probability. Use this case to calculate an action’s importance weight and check for missing support.

**Worked reasoning.** For 0.6 versus 0.3 the weight is two. A zero logging probability provides no example for that candidate action.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 24.6.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>logged_probability</code> | <code>0.5</code> |
| Line 2 · <code>target_probability</code> | <code>0.5</code> |
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 24-reinforcement-learning/06-advanced-topics-optional/examples/24-6-1.py`. [Open the script](examples/24-6-1.py).

```python
logged_probability = 0.5
target_probability=0.5
print(target_probability/logged_probability if logged_probability else 'no support')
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

<a id="lesson-24-6-1-part-3"></a>

<p class="lesson-band"><strong>Section 24.6.1 / Steps 6–7 · Model and app · What two requirements does this log fail for the proposed off-policy comparison?</strong></p>

<a id="lesson-24-6-1-step-6"></a>

## 6. Show how to apply the concept to a model

Off-policy evaluation needs logged action propensities and adequate overlap. Both are missing for the proposed channel comparison here.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-6-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Both are missing for the proposed channel comparison here.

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

<a id="quiz-24-6-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `logged_probability` to `0.1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-6-1.md) · [Fresh retry](practice/24-6-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-24-6-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Off-policy evaluation needs logged action propensities and adequate overlap. Both are missing for the proposed channel comparison here.

**Check your understanding.** What two requirements does this log fail for the proposed off-policy comparison?

**Try it.** A logged action had probability 0.25, while a candidate policy would choose it with probability 0.5. What is its one-step importance ratio?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-24-6-1)

**You’re ready to continue when you can calculate an action’s importance weight and check for missing support** on the closing exercise and explain how you checked your answer.

**Next unit.** [24.7 · Applications and Tools](../07-applications-and-tools/README.md#applications-and-tools). There you will identify the pieces needed to turn a static decision problem into an interactive experiment.

<!-- learning-navigation: start 24.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 12 of 13 in this chapter**
> 📍 Course step 414 of 579 · Current lesson 24.6.1
>
> **[Next → 24.7 Applications and Tools](../07-applications-and-tools/README.md#applications-and-tools)**
>
> [← Previous · 24.6 Advanced Topics (Optional)](README.md#advanced-topics-optional)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-6-1)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/06-advanced-topics-optional/figures/24-6-1.png)

<!-- learning-navigation: end 24.6.1 bottom -->
