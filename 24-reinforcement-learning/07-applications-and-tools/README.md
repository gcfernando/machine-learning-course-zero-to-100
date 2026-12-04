<!-- node-id: 24.7; role: topic -->
# Applications and Tools

**By the end of this unit, you can identify the pieces needed to turn a static decision problem into an interactive experiment.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [24 Reinforcement Learning](../README.md#reinforcement-learning) → 24.7 Applications and Tools

**Build on the parent lesson.** [24 · Reinforcement Learning](../README.md#reinforcement-learning) introduces how to identify which action outcomes a historical contact table cannot show.

**Before you start.** A policy chooses actions. A state describes the situation, and a reward is a numerical consequence assigned under a stated rule. [Revisit 3.1 · Probability Theory](../../03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Applications and Tools](#lesson-24-7-part-1) · [2. Work it out · Identify the pieces needed to turn a static decision problem into an interactive experiment](#lesson-24-7-part-2) · [3. Model and app · What contract fields would a sequential decision system need beyond the current query?](#lesson-24-7-part-3) · [Practice and answers](#lesson-24-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 24.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 13 of 13 in this chapter**
> 📍 Course step 415 of 579 · Current lesson 24.7
>
> **[Next → 25 Machine learning system design](../../25-machine-learning-system-design/README.md#machine-learning-system-design)**
>
> [← Previous · 24.6.1 Evaluate a Policy From Logged Data](../06-advanced-topics-optional/01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-7)

<!-- learning-navigation: end 24.7 top -->

</details>

<a id="lesson-24-7-part-1"></a>

<p class="lesson-band"><strong>Topic 24.7 / Steps 1–3 · Applications and Tools</strong></p>

<a id="lesson-24-7-step-1"></a>

## 1. Introduction: build intuition

Choosing a different action in a spreadsheet does not generate a new next state or reward. What ends a simulator episode?

A real sequential decision client would need a defined state, action and reward record.

<a id="lesson-24-7-step-2"></a>

## 2. What it is and why it matters

In a small warehouse simulator, reaching the delivery bay terminates the task. Reaching a time limit truncates observation. Record both flags so learning and evaluation can apply the intended bootstrap and reporting rules. Test policies on the CPU simulator before drawing application conclusions.

**In the shared project.** Reinforcement learning studies an agent choosing actions over time. Its state describes the situation, an action changes what happens, and a reward measures immediate value. A policy chooses actions from states.

<a id="lesson-24-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a sequential decision model when actions affect later opportunities. A static call table contains only the action actually recorded for each opportunity.

Choose an environment whose dynamics, episode boundaries and reward represent the intended decision.

<a id="lesson-24-7-part-2"></a>

<p class="lesson-band"><strong>Topic 24.7 / Steps 4–5 · Work it out · Identify the pieces needed to turn a static decision problem into an interactive experiment</strong></p>

<a id="lesson-24-7-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![ending = 'bay' gives True False.](../../assets/figures/24-reinforcement-learning/07-applications-and-tools/figures/24-7.png)

Follow the input into the calculation. The flags identify different causes of episode completion. A deployment needs its own evaluation of action constraints and recovery.

<a id="lesson-24-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Choosing a different action in a spreadsheet does not generate a new next state or reward. Use this case to identify the pieces needed to turn a static decision problem into an interactive experiment.

**Worked reasoning.** An interactive environment must define what follows each allowed action.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 24.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>ending</code> | <code>&#x27;bay&#x27;</code> |
| Terminal · final line | <code>True False</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 24-reinforcement-learning/07-applications-and-tools/examples/24-7.py`. [Open the script](examples/24-7.py).

```python
ending = 'bay'
print(ending=='bay',ending=='time')
```

Expected output

```text
True False
```

<details markdown="1"><summary>Shared project comparison · schema</summary>

**Hand check on the call records.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

</details>

<a id="lesson-24-7-part-3"></a>

<p class="lesson-band"><strong>Topic 24.7 / Steps 6–7 · Model and app · What contract fields would a sequential decision system need beyond the current query?</strong></p>

<a id="lesson-24-7-step-6"></a>

## 6. Show how to apply the concept to a model

A real sequential decision client would need a defined state, action and reward record. The demo's single request has a narrower contract.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-24-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

The demo's single request has a narrower contract.

First submit the valid request. A negative count is stopped by the form; sending it directly to the API produces a validation error before scoring.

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

<a id="quiz-24-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `ending` to `'time'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-7.md) · [Fresh retry](practice/24-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-24-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A real sequential decision client would need a defined state, action and reward record. The demo's single request has a narrower contract.

**Check your understanding.** What contract fields would a sequential decision system need beyond the current query?

**Try it.** Would the static pre-call CSV alone provide a complete interactive training environment?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-24-7)

**You’re ready to continue when you can identify the pieces needed to turn a static decision problem into an interactive experiment** on the closing exercise and explain how you checked your answer.

**Next unit.** [25 · Machine Learning System Design](../../25-machine-learning-system-design/README.md#machine-learning-system-design). There you will trace a decision deadline through the pieces of a prediction service.

<!-- learning-navigation: start 24.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 13 of 13 in this chapter**
> 📍 Course step 415 of 579 · Current lesson 24.7
>
> **[Next → 25 Machine learning system design](../../25-machine-learning-system-design/README.md#machine-learning-system-design)**
>
> [← Previous · 24.6.1 Evaluate a Policy From Logged Data](../06-advanced-topics-optional/01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-7)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/07-applications-and-tools/figures/24-7.png)

<!-- learning-navigation: end 24.7 bottom -->
