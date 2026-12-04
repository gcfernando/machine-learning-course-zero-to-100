<!-- node-id: 15.8.1; role: section -->
# Check Which Outcomes You Can Observe

**By the end of this unit, you can identify which outcomes a logging policy allows you to observe.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.8 Offline vs. Online Evaluation](README.md#offline-vs-online-evaluation) → 15.8.1 Check Which Outcomes You Can Observe

**Build on the parent lesson.** [15.8 · Offline vs. Online Evaluation](README.md#offline-vs-online-evaluation) introduces how to distinguish estimating historical prediction quality from testing the effect of using a policy.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Check Which Outcomes You Can Observe](#lesson-15-8-1-part-1) · [2. Work it out · Identify which outcomes a logging policy allows you to observe](#lesson-15-8-1-part-2) · [3. Model and app · Why can an unfinished follow-up window not supply a confirmed negative?](#lesson-15-8-1-part-3) · [Practice and answers](#lesson-15-8-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.8.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 22 of 22 in this chapter**
> 📍 Course step 297 of 579 · Current lesson 15.8.1
>
> **[Next → 16 Interpretability and explainable AI](../../16-interpretability-and-explainable-ai-xai/README.md#interpretability-and-explainable-ai)**
>
> [← Previous · 15.8 Offline vs. Online Evaluation](README.md#offline-vs-online-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-8-1)

<!-- learning-navigation: end 15.8.1 top -->

</details>

<a id="lesson-15-8-1-part-1"></a>

<p class="lesson-band"><strong>Section 15.8.1 / Steps 1–3 · Check Which Outcomes You Can Observe</strong></p>

<a id="lesson-15-8-1-step-1"></a>

## 1. Introduction: build intuition

If only contacted customers are followed up, draw an empty results column for the others. Who can ever receive an observed outcome?

An unfinished seven-day window cannot provide a confirmed negative.

<a id="lesson-15-8-1-step-2"></a>

## 2. What it is and why it matters

Twenty applications yield three known, two pending and fifteen unobserved decisions. Resolve pending labels only when mature. The unobserved population can have different risk from the labeled group. An independently randomized audit can estimate missing outcomes if sampling and measurement assumptions hold.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-8-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Inspect who can acquire an observed outcome before evaluating a policy from selectively labeled data.

<a id="lesson-15-8-1-part-2"></a>

<p class="lesson-band"><strong>Section 15.8.1 / Steps 4–5 · Work it out · Identify which outcomes a logging policy allows you to observe</strong></p>

<a id="lesson-15-8-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![known = 3 gives 3 2 15.](../../assets/figures/15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/figures/15-8-1.png)

Follow the input into the calculation. Even when all five selected cases mature, fifteen others lack outcomes. The overall miss rate is still unidentified from this log.

<a id="lesson-15-8-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If only contacted customers are followed up, draw an empty results column for the others. Use this case to identify which outcomes a logging policy allows you to observe.

**Worked reasoning.** Success among contacted people cannot by itself fill in those missing outcomes.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.8.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>known</code> | <code>3</code> |
| Line 2 · <code>pending</code> | <code>2</code> |
| Terminal · final line | <code>3 2 15</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/examples/15-8-1.py`. [Open the script](examples/15-8-1.py).

```python
known = 3
pending=5-known
print(known,pending,15)
```

Expected output

```text
3 2 15
```

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-15-8-1-part-3"></a>

<p class="lesson-band"><strong>Section 15.8.1 / Steps 6–7 · Model and app · Why can an unfinished follow-up window not supply a confirmed negative?</strong></p>

<a id="lesson-15-8-1-step-6"></a>

## 6. Show how to apply the concept to a model

An unfinished seven-day window cannot provide a confirmed negative. Inspect outcome availability before comparing a running policy with its history.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-8-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Inspect outcome availability before comparing a running policy with its history.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-15-8-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `known` to `4`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-8-1.md) · [Fresh retry](practice/15-8-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-8-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An unfinished seven-day window cannot provide a confirmed negative. Inspect outcome availability before comparing a running policy with its history.

**Check your understanding.** Why can an unfinished follow-up window not supply a confirmed negative?

**Try it.** If only contacted customers receive follow-up, can precision among their recorded outcomes establish the benefit of contacting everyone?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-8-1)

**You’re ready to continue when you can identify which outcomes a logging policy allows you to observe** on the closing exercise and explain how you checked your answer.

**Next unit.** [16 · Interpretability and Explainable AI (XAI)](../../16-interpretability-and-explainable-ai-xai/README.md#interpretability-and-explainable-ai). There you will distinguish an explanation of a model score from a claim about a real-world cause.

<!-- learning-navigation: start 15.8.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 22 of 22 in this chapter**
> 📍 Course step 297 of 579 · Current lesson 15.8.1
>
> **[Next → 16 Interpretability and explainable AI](../../16-interpretability-and-explainable-ai-xai/README.md#interpretability-and-explainable-ai)**
>
> [← Previous · 15.8 Offline vs. Online Evaluation](README.md#offline-vs-online-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-8-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/figures/15-8-1.png)

<!-- learning-navigation: end 15.8.1 bottom -->
