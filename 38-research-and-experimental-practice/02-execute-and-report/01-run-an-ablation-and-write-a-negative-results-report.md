<!-- node-id: 38.2.1; role: section -->
# Run an Ablation and Write a Negative-Results Report

**By the end of this unit, you can isolate one feature’s contribution with an ablation comparison.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [38 Research and Experimental Practice](../README.md#research-and-experimental-practice) → [38.2 Execute and Report](README.md#execute-and-report) → 38.2.1 Run an Ablation and Write a Negative-Results Report

**Build on the parent lesson.** [38.2 · Execute and Report](README.md#execute-and-report) introduces how to report a reproduction even when the improvement is smaller than expected.

**Before you start.** A protocol states in advance what you will compare and how. An independent result comes from evidence that did not select the original finding. [Revisit 15.6.1 · Selection Principles](../../15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/01-selection-principles.md#selection-principles).

<!-- unit-reading-map -->

**In this unit**

[1. Run an Ablation and Write a Negative-Results Report](#lesson-38-2-1-part-1) · [2. Work it out · Isolate one feature’s contribution with an ablation comparison](#lesson-38-2-1-part-2) · [3. Model and app · What happened to the metric and decisions when the training fraction replaced the fitted probabilities?](#lesson-38-2-1-part-3) · [Practice and answers](#lesson-38-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 38.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 5 of 9 in this chapter**
> 📍 Course step 553 of 579 · Current lesson 38.2.1
>
> **[Next → 38.3 Advanced Electives](../03-advanced-electives/README.md#advanced-electives)**
>
> [← Previous · 38.2 Execute and Report](README.md#execute-and-report)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-2-1)

<!-- learning-navigation: end 38.2.1 top -->

</details>

<a id="lesson-38-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 38.2.1 / Steps 1–3 · Run an Ablation and Write a Negative-Results Report</strong></p>

<a id="lesson-38-2-1-step-1"></a>

## 1. Introduction: build intuition

Fit one candidate with channel and another without it. Can an added feature hurt on held-out data?

Removing the features and predicting the training fraction provides a simple reference.

<a id="lesson-38-2-1-step-2"></a>

## 2. What it is and why it matters

A new sensor may duplicate a signal or encode random noise. Keep the same train/test rows, fit procedure and scoring rule while removing only that sensor. With error as the metric, a positive new-minus-old difference indicates harm. Test an alternative explanation using a deliberately irrelevant feature.

**In the shared project.** An experiment fixes a question, comparison, measurement and evaluation procedure. A replication repeats a declared procedure. An ablation examines what changes when one component is removed under controlled conditions.

<a id="lesson-38-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use controlled comparisons for a research claim. When multiple things change, describe the result as a combined change until you can isolate its cause.

Use an ablation when the goal is to isolate the contribution of one modeling choice.

<a id="lesson-38-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 38.2.1 / Steps 4–5 · Work it out · Isolate one feature’s contribution with an ablation comparison</strong></p>

<a id="lesson-38-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![new_error = 1.3 gives 0.3.](../../assets/figures/38-research-and-experimental-practice/02-execute-and-report/figures/38-2-1.png)

Follow the input into the calculation. Publish a failure at the frozen setting. Follow-up fixes address a new hypothesis and need a new evaluation plan.

<a id="lesson-38-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Fit one candidate with channel and another without it. Use this case to isolate one feature’s contribution with an ablation comparison.

**Worked reasoning.** Keep data splits, fitting procedure and metric fixed so the comparison addresses the contribution of channel.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 38.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>new_error</code> | <code>1.3</code> |
| Terminal · final line | <code>0.3</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 38-research-and-experimental-practice/02-execute-and-report/examples/38-2-1.py`. [Open the script](examples/38-2-1.py).

```python
new_error = 1.3
print(round(new_error-1.0,2))
```

Expected output

```text
0.3
```

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-38-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 38.2.1 / Steps 6–7 · Model and app · What happened to the metric and decisions when the training fraction replaced the fitted probabilities?</strong></p>

<a id="lesson-38-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

The constant scored 0.210938 on the 96 final calls, lower than the fitted model’s 0.215159. The two policies produced the same 96 contact recommendations.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-38-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Report its lower final error and equal contact actions.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="quiz-38-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `new_error` to `1.0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-2-1.md) · [Fresh retry](practice/38-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-38-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Removing the features and predicting the training fraction provides a simple reference. Report its lower final error and equal contact actions.

**Check your understanding.** What happened to the metric and decisions when the training fraction replaced the fitted probabilities?

**Try it.** To test the contribution of channel, what should change between two ablation runs?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-38-2-1)

**You’re ready to continue when you can isolate one feature’s contribution with an ablation comparison** on the closing exercise and explain how you checked your answer.

**Next unit.** [38.3 · Advanced Electives](../03-advanced-electives/README.md#advanced-electives). There you will decide whether a specialization has an appropriate observation and a testable objective.

<!-- learning-navigation: start 38.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 5 of 9 in this chapter**
> 📍 Course step 553 of 579 · Current lesson 38.2.1
>
> **[Next → 38.3 Advanced Electives](../03-advanced-electives/README.md#advanced-electives)**
>
> [← Previous · 38.2 Execute and Report](README.md#execute-and-report)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-2-1)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/02-execute-and-report/figures/38-2-1.png)

<!-- learning-navigation: end 38.2.1 bottom -->
