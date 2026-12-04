<!-- node-id: 15.6.4; role: section -->
# Compare Paired Results and Practical Effects

**By the end of this unit, you can calculate a paired loss difference and interpret its sign.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.6 Model Selection and Comparison](README.md#model-selection-and-comparison) → 15.6.4 Compare Paired Results and Practical Effects

**Build on the parent lesson.** [15.6 · Model Selection and Comparison](README.md#model-selection-and-comparison) introduces how to declare an evaluation rule for choosing between competing models.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Compare Paired Results and Practical Effects](#lesson-15-6-4-part-1) · [2. Work it out · Calculate a paired loss difference and interpret its sign](#lesson-15-6-4-part-2) · [3. Model and app · Which two effects should a paired score-and-policy comparison report?](#lesson-15-6-4-part-3) · [Practice and answers](#lesson-15-6-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.6.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 19 of 22 in this chapter**
> 📍 Course step 294 of 579 · Current lesson 15.6.4
>
> **[Next → 15.7 Robustness and Reliability Testing](../07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing)**
>
> [← Previous · 15.6.3 Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md#information-criteria-statistical-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-6-4)

<!-- learning-navigation: end 15.6.4 top -->

</details>

<a id="lesson-15-6-4-part-1"></a>

<p class="lesson-band"><strong>Section 15.6.4 / Steps 1–3 · Compare Paired Results and Practical Effects</strong></p>

<a id="lesson-15-6-4-step-1"></a>

## 1. Introduction: build intuition

If candidate and baseline losses are 0.10 and 0.14 on one call, candidate minus baseline is −0.04. Is a measured improvement large enough to matter?

Compare both methods on the very same calls.

<a id="lesson-15-6-4-step-2"></a>

## 2. What it is and why it matters

A system requires an average saving of two minutes per case. Paired savings of 1,3,2 average exactly two. This passes the size criterion but the variation matters. Prespecify a confidence procedure and enough effective units before deployment.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-6-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Measure practical effect sizes on paired cases alongside statistical uncertainty.

<a id="lesson-15-6-4-part-2"></a>

<p class="lesson-band"><strong>Section 15.6.4 / Steps 4–5 · Work it out · Calculate a paired loss difference and interpret its sign</strong></p>

<a id="lesson-15-6-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![saved = [1, 3, 2] gives True.](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-4.png)

Follow the input into the calculation. The threshold is a practical decision rule. Its boolean result is not a statistical test.

<a id="lesson-15-6-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If candidate and baseline losses are 0.10 and 0.14 on one call, candidate minus baseline is −0.04. Use this case to calculate a paired loss difference and interpret its sign.

**Worked reasoning.** A negative difference favors the candidate when lower loss is better.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.6.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>saved</code> | <code>[1, 3, 2]</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/examples/15-6-4.py`. [Open the script](examples/15-6-4.py).

```python
saved = [1, 3, 2]
from statistics import mean
print(mean(saved)>=2)
```

Expected output

```text
True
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

<a id="lesson-15-6-4-part-3"></a>

<p class="lesson-band"><strong>Section 15.6.4 / Steps 6–7 · Model and app · Which two effects should a paired score-and-policy comparison report?</strong></p>

<a id="lesson-15-6-4-step-6"></a>

## 6. Show how to apply the concept to a model

The fitted model’s mean squared probability error exceeds the baseline’s by about 0.004221. Both policies contact everyone, so their contact decisions and final utility are identical.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-6-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The observed Brier difference and the zero difference in contact actions tell complementary stories.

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

<a id="quiz-15-6-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `saved` to `[1, 1, 2]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-6-4.md) · [Fresh retry](practice/15-6-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-6-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare both methods on the very same calls. The observed Brier difference and the zero difference in contact actions tell complementary stories.

**Check your understanding.** Which two effects should a paired score-and-policy comparison report?

**Try it.** For three illustrative calls, candidate loss minus baseline loss is −0.01, 0.02 and −0.04. What is the average paired change?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-6-4)

**You’re ready to continue when you can calculate a paired loss difference and interpret its sign** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.7 · Robustness and Reliability Testing](../07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing). There you will design separate probes for an unfamiliar valid value and an invalid value.

<!-- learning-navigation: start 15.6.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 19 of 22 in this chapter**
> 📍 Course step 294 of 579 · Current lesson 15.6.4
>
> **[Next → 15.7 Robustness and Reliability Testing](../07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing)**
>
> [← Previous · 15.6.3 Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md#information-criteria-statistical-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-6-4)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6-4.png)

<!-- learning-navigation: end 15.6.4 bottom -->
