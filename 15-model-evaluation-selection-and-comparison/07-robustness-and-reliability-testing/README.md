<!-- node-id: 15.7; role: topic -->
# Robustness and Reliability Testing

**By the end of this unit, you can design separate probes for an unfamiliar valid value and an invalid value.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → 15.7 Robustness and Reliability Testing

**Build on the parent lesson.** [15 · Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) introduces how to choose a measure that evaluates the part of a prediction system you care about.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Robustness and Reliability Testing](#lesson-15-7-part-1) · [2. Work it out · Design separate probes for an unfamiliar valid value and an invalid value](#lesson-15-7-part-2) · [3. Model and app · How is a synthetic invalid request different from a wrong prediction?](#lesson-15-7-part-3) · [Practice and answers](#lesson-15-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 20 of 22 in this chapter**
> 📍 Course step 295 of 579 · Current lesson 15.7
>
> **[Next → 15.8 Offline vs. Online Evaluation](../08-offline-vs-online-evaluation/README.md#offline-vs-online-evaluation)**
>
> [← Previous · 15.6.4 Compare Paired Results and Practical Effects](../06-model-selection-and-comparison/04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-7)

<!-- learning-navigation: end 15.7 top -->

</details>

<a id="lesson-15-7-part-1"></a>

<p class="lesson-band"><strong>Topic 15.7 / Steps 1–3 · Robustness and Reliability Testing</strong></p>

<a id="lesson-15-7-step-1"></a>

## 1. Introduction: build intuition

Six earlier contacts is a possible count. What changes when the target mix shifts?

Use deliberately malformed requests to check reliability separately from scoring clean held-out events.

<a id="lesson-15-7-step-2"></a>

## 2. What it is and why it matters

Two stable subgroup error rates of 10% and 40% can yield different overall error when the high-risk subgroup grows. Weight each error rate by its population share. An observed mix change is reason to investigate; future accuracy still depends on outcomes.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Test valid boundary inputs and invalid requests separately when verifying reliability.

<a id="lesson-15-7-part-2"></a>

<p class="lesson-band"><strong>Topic 15.7 / Steps 4–5 · Work it out · Design separate probes for an unfamiliar valid value and an invalid value</strong></p>

<a id="lesson-15-7-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![risk_share = 0.2 gives 0.16.](../../assets/figures/15-model-evaluation-selection-and-comparison/07-robustness-and-reliability-testing/figures/15-7.png)

Follow the input into the calculation. This scenario holds conditional error fixed. Stress results depend on that assumption.

<a id="lesson-15-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Six earlier contacts is a possible count. Use this case to design separate probes for an unfamiliar valid value and an invalid value.

**Worked reasoning.** A negative count is impossible. Test acceptance and the appropriate response separately from any claim about prediction accuracy.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>risk_share</code> | <code>0.2</code> |
| Terminal · final line | <code>0.16</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/07-robustness-and-reliability-testing/examples/15-7.py`. [Open the script](examples/15-7.py).

```python
risk_share = 0.2
print(round((1-risk_share)*.1+risk_share*.4,2))
```

Expected output

```text
0.16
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

<a id="lesson-15-7-part-3"></a>

<p class="lesson-band"><strong>Topic 15.7 / Steps 6–7 · Model and app · How is a synthetic invalid request different from a wrong prediction?</strong></p>

<a id="lesson-15-7-step-6"></a>

## 6. Show how to apply the concept to a model

Use deliberately malformed requests to check reliability separately from scoring clean held-out events.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use deliberately malformed requests to check reliability separately from scoring clean held-out events.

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

<a id="quiz-15-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `risk_share` to `0.5`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-7.md) · [Fresh retry](practice/15-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-15-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use deliberately malformed requests to check reliability separately from scoring clean held-out events.

**Check your understanding.** How is a synthetic invalid request different from a wrong prediction?

**Try it.** Compare two robustness probes: six earlier contacts and a negative earlier-contact count. What behavior should each test?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-7)

**You’re ready to continue when you can design separate probes for an unfamiliar valid value and an invalid value** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.8 · Offline vs. Online Evaluation](../08-offline-vs-online-evaluation/README.md#offline-vs-online-evaluation). There you will distinguish estimating historical prediction quality from testing the effect of using a policy.

<!-- learning-navigation: start 15.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 20 of 22 in this chapter**
> 📍 Course step 295 of 579 · Current lesson 15.7
>
> **[Next → 15.8 Offline vs. Online Evaluation](../08-offline-vs-online-evaluation/README.md#offline-vs-online-evaluation)**
>
> [← Previous · 15.6.4 Compare Paired Results and Practical Effects](../06-model-selection-and-comparison/04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-7)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/07-robustness-and-reliability-testing/figures/15-7.png)

<!-- learning-navigation: end 15.7 bottom -->
