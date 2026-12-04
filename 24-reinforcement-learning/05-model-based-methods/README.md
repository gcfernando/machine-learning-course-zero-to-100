<!-- node-id: 24.5; role: topic -->
# Model-Based Methods

**By the end of this unit, you can distinguish successful simulation from evidence about a real environment.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [24 Reinforcement Learning](../README.md#reinforcement-learning) → 24.5 Model-Based Methods

**Build on the parent lesson.** [24 · Reinforcement Learning](../README.md#reinforcement-learning) introduces how to identify which action outcomes a historical contact table cannot show.

**Before you start.** A policy chooses actions. A state describes the situation, and a reward is a numerical consequence assigned under a stated rule. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Model-Based Methods](#lesson-24-5-part-1) · [2. Work it out · Distinguish successful simulation from evidence about a real environment](#lesson-24-5-part-2) · [3. Model and app · Why can't the label generator automatically serve as an intervention simulator?](#lesson-24-5-part-3) · [Practice and answers](#lesson-24-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 10 of 13 in this chapter**
> 📍 Course step 412 of 579 · Current lesson 24.5
>
> **[Next → 24.6 Advanced Topics (Optional)](../06-advanced-topics-optional/README.md#advanced-topics-optional)**
>
> [← Previous · 24.4.4 Verify a Tabular RL Experiment](../04-model-free-methods/04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-5)

<!-- learning-navigation: end 24.5 top -->

</details>

<a id="lesson-24-5-part-1"></a>

<p class="lesson-band"><strong>Topic 24.5 / Steps 1–3 · Model-Based Methods</strong></p>

<a id="lesson-24-5-step-1"></a>

## 1. Introduction: build intuition

A learned simulator may overestimate responses to contact. What does an empirical transition model estimate?

A learned simulator needs evidence about transitions after actions.

<a id="lesson-24-5-step-2"></a>

## 2. What it is and why it matters

A planning system learns how the environment changes. At one state-action pair, count successor states from logged experience and normalize by visits. Rollouts then use this estimated distribution. Repeatedly querying a flawed learned model can compound its errors.

**In the shared project.** Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

<a id="lesson-24-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sequential decision model when actions affect later opportunities. A static call table contains only the action actually recorded for each opportunity.

Use planning with an estimated model only after testing how its errors affect candidate actions.

<a id="lesson-24-5-part-2"></a>

<p class="lesson-band"><strong>Topic 24.5 / Steps 4–5 · Work it out · Distinguish successful simulation from evidence about a real environment</strong></p>

<a id="lesson-24-5-step-4"></a>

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

![next_states = ['left', 'right', 'right'] gives 0.667.](../../assets/figures/24-reinforcement-learning/05-model-based-methods/figures/24-5.png)

Follow the input into the calculation. State-action pairs absent from the log have no empirical transition estimate without an extra modeling assumption.

<a id="lesson-24-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A learned simulator may overestimate responses to contact. Use this case to distinguish successful simulation from evidence about a real environment.

**Worked reasoning.** A policy rewarded by that simulator inherits the assumption. Check its predictions against independent observations before trusting the policy.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 24.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>next_states</code> | <code>[&#x27;left&#x27;, &#x27;right&#x27;, &#x27;right&#x27;]</code> |
| Terminal · final line | <code>0.667</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 24-reinforcement-learning/05-model-based-methods/examples/24-5.py`. [Open the script](examples/24-5.py).

```python
next_states = ['left', 'right', 'right']
print(round(next_states.count('right')/len(next_states),3))
```

Expected output

```text
0.667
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

<a id="lesson-24-5-part-3"></a>

<p class="lesson-band"><strong>Topic 24.5 / Steps 6–7 · Model and app · Why can&#x27;t the label generator automatically serve as an intervention simulator?</strong></p>

<a id="lesson-24-5-step-6"></a>

## 6. Show how to apply the concept to a model

A learned simulator needs evidence about transitions after actions. The subscription generator defines labels without modeling intervention effects.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

The subscription generator defines labels without modeling intervention effects.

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

<a id="quiz-24-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `next_states` to `['right', 'right']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-5.md) · [Fresh retry](practice/24-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-24-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A learned simulator needs evidence about transitions after actions. The subscription generator defines labels without modeling intervention effects.

**Check your understanding.** Why can't the label generator automatically serve as an intervention simulator?

**Try it.** A simulated contact policy performs well using an estimated customer-transition model. What separate source of error should you test?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-24-5)

**You’re ready to continue when you can distinguish successful simulation from evidence about a real environment** on the closing exercise and explain how you checked your answer.

**Next unit.** [24.6 · Advanced Topics (Optional)](../06-advanced-topics-optional/README.md#advanced-topics-optional). There you will explain why a delayed reward is difficult to attribute to one action.

<!-- learning-navigation: start 24.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 10 of 13 in this chapter**
> 📍 Course step 412 of 579 · Current lesson 24.5
>
> **[Next → 24.6 Advanced Topics (Optional)](../06-advanced-topics-optional/README.md#advanced-topics-optional)**
>
> [← Previous · 24.4.4 Verify a Tabular RL Experiment](../04-model-free-methods/04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-5)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/05-model-based-methods/figures/24-5.png)

<!-- learning-navigation: end 24.5 bottom -->
