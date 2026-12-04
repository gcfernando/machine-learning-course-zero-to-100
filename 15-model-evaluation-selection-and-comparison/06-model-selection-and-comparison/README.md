<!-- node-id: 15.6; role: topic -->
# Model Selection and Comparison

**By the end of this unit, you can declare an evaluation rule for choosing between competing models.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → 15.6 Model Selection and Comparison

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 15.6.1 | Section | [Selection Principles](01-selection-principles.md#selection-principles) |
| 15.6.2 | Section | [Statistical Comparison](02-statistical-comparison.md#statistical-comparison) |
| 15.6.3 | Section | [Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md#information-criteria-statistical-models) |
| 15.6.4 | Section | [Compare Paired Results and Practical Effects](04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects) |

**Build on the parent lesson.** [15 · Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) introduces how to choose a measure that evaluates the part of a prediction system you care about.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Model Selection and Comparison](#lesson-15-6-part-1) · [2. Work it out · Declare an evaluation rule for choosing between competing models](#lesson-15-6-part-2) · [3. Model and app · What is the first reference to inspect before selecting the trained model?](#lesson-15-6-part-3) · [Practice and answers](#lesson-15-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 15 of 22 in this chapter**
> 📍 Course step 290 of 579 · Current lesson 15.6
>
> **[Next → 15.6.1 Selection Principles](01-selection-principles.md#selection-principles)**
>
> [← Previous · 15.5 Error Analysis](../05-error-analysis/README.md#error-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-6)

<!-- learning-navigation: end 15.6 top -->

</details>

<a id="lesson-15-6-part-1"></a>

<p class="lesson-band"><strong>Topic 15.6 / Steps 1–3 · Model Selection and Comparison</strong></p>

<a id="lesson-15-6-step-1"></a>

## 1. Introduction: build intuition

One model is faster and another is slightly more accurate. What is the first reference to inspect before selecting the trained model?

Inspect the baseline before accepting any trained predictor.

<a id="lesson-15-6-step-2"></a>

## 2. What it is and why it matters

**Choose with a development scorecard** Lower error is better. Compare paired errors on the same development cases. Freeze candidates, ties and practical improvement before opening final outcomes. Picking the smallest number from many noisy evaluations can select luck.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Compare candidate models on the same cases and under the same deployment constraints.

<a id="lesson-15-6-part-2"></a>

<p class="lesson-band"><strong>Topic 15.6 / Steps 4–5 · Work it out · Declare an evaluation rule for choosing between competing models</strong></p>

<a id="lesson-15-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![candidate_error = 4 gives 1.](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6.png)

Follow the input into the calculation. A positive difference favors the candidate. Verify uncertainty, runtime and deployment cost.

<a id="lesson-15-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One model is faster and another is slightly more accurate. Use this case to declare an evaluation rule for choosing between competing models.

**Worked reasoning.** Specify the required response time and how to compare accuracy before inspecting the final test result.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>candidate_error</code> | <code>4</code> |
| Line 2 · <code>baseline_error</code> | <code>5</code> |
| Terminal · final line | <code>1</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/examples/15-6.py`. [Open the script](examples/15-6.py).

```python
candidate_error = 4
baseline_error=5
print(baseline_error-candidate_error)
```

Expected output

```text
1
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

<a id="lesson-15-6-part-3"></a>

<p class="lesson-band"><strong>Topic 15.6 / Steps 6–7 · Model and app · What is the first reference to inspect before selecting the trained model?</strong></p>

<a id="lesson-15-6-step-6"></a>

## 6. Show how to apply the concept to a model

Inspect the baseline before accepting any trained predictor. The fixed final comparison favors the baseline on probability error.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

The fixed final comparison favors the baseline on probability error.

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

<a id="quiz-15-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `candidate_error` to `6`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-6.md) · [Fresh retry](practice/15-6.md). Move on when you can justify your output on a new case.

- [15.6.1 Selection Principles](01-selection-principles.md)
- [15.6.2 Statistical Comparison](02-statistical-comparison.md)
- [15.6.3 Information Criteria (Statistical Models)](03-information-criteria-statistical-models.md)
- [15.6.4 Compare Paired Results and Practical Effects](04-compare-paired-results-and-practical-effects.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-15-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Inspect the baseline before accepting any trained predictor. The fixed final comparison favors the baseline on probability error.

**Check your understanding.** What is the first reference to inspect before selecting the trained model?

**Try it.** One candidate has lower error and another has lower latency. When should their trade-off be specified?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-6)

**You’re ready to continue when you can declare an evaluation rule for choosing between competing models** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.6.1 · Selection Principles](01-selection-principles.md#selection-principles). There you will keep model selection evidence distinct from a final performance estimate.

<!-- learning-navigation: start 15.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 15 of 22 in this chapter**
> 📍 Course step 290 of 579 · Current lesson 15.6
>
> **[Next → 15.6.1 Selection Principles](01-selection-principles.md#selection-principles)**
>
> [← Previous · 15.5 Error Analysis](../05-error-analysis/README.md#error-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-6)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/figures/15-6.png)

<!-- learning-navigation: end 15.6 bottom -->
