<!-- node-id: 24.4.4; role: section -->
# Verify a Tabular RL Experiment

**By the end of this unit, you can separate checking an update rule from assessing a learned policy.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [24 Reinforcement Learning](../README.md#reinforcement-learning) → [24.4 Model-Free Methods](README.md#model-free-methods) → 24.4.4 Verify a Tabular RL Experiment

**Build on the parent lesson.** [24.4 · Model-Free Methods](README.md#model-free-methods) introduces how to update an action estimate from an observed transition.

**Before you start.** A policy chooses actions. A state describes the situation, and a reward is a numerical consequence assigned under a stated rule. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Verify a Tabular RL Experiment](#lesson-24-4-4-part-1) · [2. Work it out · Separate checking an update rule from assessing a learned policy](#lesson-24-4-4-part-2) · [3. Model and app · Which histories would you reserve when evaluating a learned sequential policy?](#lesson-24-4-4-part-3) · [Practice and answers](#lesson-24-4-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24.4.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 9 of 13 in this chapter**
> 📍 Course step 411 of 579 · Current lesson 24.4.4
>
> **[Next → 24.5 Model-Based Methods](../05-model-based-methods/README.md#model-based-methods)**
>
> [← Previous · 24.4.3 Actor–Critic Methods](03-actor-critic-methods.md#actorcritic-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-4-4)

<!-- learning-navigation: end 24.4.4 top -->

</details>

<a id="lesson-24-4-4-part-1"></a>

<p class="lesson-band"><strong>Section 24.4.4 / Steps 1–3 · Verify a Tabular RL Experiment</strong></p>

<a id="lesson-24-4-4-step-1"></a>

## 1. Introduction: build intuition

Work one state-action update by hand and compare with code. What belongs in a held-out policy evaluation?

Separate random seeds, training episodes and evaluation episodes in the miniature.

<a id="lesson-24-4-4-step-2"></a>

## 2. What it is and why it matters

Train a Q table with exploration. Freeze it before evaluation. Use separate episode seeds and compare the greedy policy against a fixed baseline on matched starts. Log successes, returns, termination and truncation counts. Updating the table on evaluation trajectories changes the experiment.

**In the shared project.** Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

<a id="lesson-24-4-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sequential decision model when actions affect later opportunities. A static call table contains only the action actually recorded for each opportunity.

Check tabular implementations on small environments with a known answer before drawing empirical conclusions.

<a id="lesson-24-4-4-part-2"></a>

<p class="lesson-band"><strong>Section 24.4.4 / Steps 4–5 · Work it out · Separate checking an update rule from assessing a learned policy</strong></p>

<a id="lesson-24-4-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![updated = False gives frozen evaluation.](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-4.png)

Follow the input into the calculation. The tabular lab records actual greedy outcomes on seeds excluded during fitting.

<a id="lesson-24-4-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Work one state-action update by hand and compare with code. Use this case to separate checking an update rule from assessing a learned policy.

**Worked reasoning.** Then evaluate the fixed policy on fresh runs. Agreement on arithmetic and good policy performance answer different questions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 24.4.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>updated</code> | <code>False</code> |
| Terminal · final line | <code>frozen evaluation</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 24-reinforcement-learning/04-model-free-methods/examples/24-4-4.py`. [Open the script](examples/24-4-4.py).

```python
updated = False
print('discard evaluation' if updated else 'frozen evaluation')
```

Expected output

```text
frozen evaluation
```

**Reproducibility.** Record training and evaluation seeds, environment version and stopping conventions. Freeze the learned table before rerunning matched test episodes. Compare the table and return distribution across reruns.

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-24-4-4-part-3"></a>

<p class="lesson-band"><strong>Section 24.4.4 / Steps 6–7 · Model and app · Which histories would you reserve when evaluating a learned sequential policy?</strong></p>

<a id="lesson-24-4-4-step-6"></a>

## 6. Show how to apply the concept to a model

Separate random seeds, training episodes and evaluation episodes in the miniature. Repeated customer calls illustrate why held-out identity also matters.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-4-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Repeated customer calls illustrate why held-out identity also matters.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-24-4-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `updated` to `True`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-4-4.md) · [Fresh retry](practice/24-4-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-24-4-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Separate random seeds, training episodes and evaluation episodes in the miniature. Repeated customer calls illustrate why held-out identity also matters.

**Check your understanding.** Which histories would you reserve when evaluating a learned sequential policy?

**Try it.** A tabular policy improves in one training run. Which test distinguishes implementation correctness from a lucky trajectory?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-24-4-4)

**You’re ready to continue when you can separate checking an update rule from assessing a learned policy** on the closing exercise and explain how you checked your answer.

**Next unit.** [24.5 · Model-Based Methods](../05-model-based-methods/README.md#model-based-methods). There you will distinguish successful simulation from evidence about a real environment.

<!-- learning-navigation: start 24.4.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 9 of 13 in this chapter**
> 📍 Course step 411 of 579 · Current lesson 24.4.4
>
> **[Next → 24.5 Model-Based Methods](../05-model-based-methods/README.md#model-based-methods)**
>
> [← Previous · 24.4.3 Actor–Critic Methods](03-actor-critic-methods.md#actorcritic-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-4-4)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-4.png)

<!-- learning-navigation: end 24.4.4 bottom -->
