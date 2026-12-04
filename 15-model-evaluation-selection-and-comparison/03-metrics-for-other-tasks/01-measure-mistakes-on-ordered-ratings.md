<!-- node-id: 15.3.1; role: section -->
# Measure Mistakes on Ordered Ratings

**By the end of this unit, you can measure how far a prediction misses on an ordered rating scale.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.3 Metrics for Other Tasks](README.md#metrics-for-other-tasks) → 15.3.1 Measure Mistakes on Ordered Ratings

**Build on the parent lesson.** [15.3 · Metrics for Other Tasks](README.md#metrics-for-other-tasks) introduces how to define an error in the units of the actual prediction task.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Measure Mistakes on Ordered Ratings](#lesson-15-3-1-part-1) · [2. Work it out · Measure how far a prediction misses on an ordered rating scale](#lesson-15-3-1-part-2) · [3. Model and app · Why is the distance between ordered rating levels an extra assumption?](#lesson-15-3-1-part-3) · [Practice and answers](#lesson-15-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 12 of 22 in this chapter**
> 📍 Course step 287 of 579 · Current lesson 15.3.1
>
> **[Next → 15.4 Visualization for Model Evaluation](../04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation)**
>
> [← Previous · 15.3 Metrics for Other Tasks](README.md#metrics-for-other-tasks)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-3-1)

<!-- learning-navigation: end 15.3.1 top -->

</details>

<a id="lesson-15-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 15.3.1 / Steps 1–3 · Measure Mistakes on Ordered Ratings</strong></p>

<a id="lesson-15-3-1-step-1"></a>

## 1. Introduction: build intuition

Against a reference rating of four, predicting three misses by one step. Are two wrong ratings equally serious?

Ordered ratings need a definition of distance between levels.

<a id="lesson-15-3-1-step-2"></a>

## 2. What it is and why it matters

The true rating is five twice. Predicting four misses by one ordered step; predicting one misses by four. Exact accuracy gives both zero credit. A project may instead charge two points for predicting four and twenty for predicting one when the true rating is five.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Use ordinal distances only when the ordering and relative penalty for larger misses are meaningful.

<a id="lesson-15-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 15.3.1 / Steps 4–5 · Work it out · Measure how far a prediction misses on an ordered rating scale</strong></p>

<a id="lesson-15-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

One customer contributes a first and a second opportunity. Hiding an outcome for practice must leave it distinct from a recorded zero.

**Miniature example.**

![pred = [4, 1] gives 2.5.](../../assets/figures/15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/figures/15-3-1.png)

Follow the input into the calculation. Mean step distance assumes adjacent steps are equally costly. A declared cost matrix can express different consequences.

<a id="lesson-15-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Against a reference rating of four, predicting three misses by one step. Use this case to measure how far a prediction misses on an ordered rating scale.

**Worked reasoning.** Predicting one misses by three steps, even though both are incorrect categories.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>pred</code> | <code>[4, 1]</code> |
| Line 2 · <code>distance</code> | <code>[1, 4]</code> |
| Terminal · final line | <code>2.5</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/examples/15-3-1.py`. [Open the script](examples/15-3-1.py).

```python
pred = [4, 1]
distance=[abs(5-p) for p in pred]
print(sum(distance)/len(distance))
```

Expected output

```text
2.5
```

<details markdown="1"><summary>Shared project comparison · labels</summary>

**Hand check on the call records.** For this constructed experiment reveal the first of each customer's two labels. This leaves 48 visible and 48 hidden labels, with all 96 input rows still present. Fourteen of the visible outcomes are positive.

From the course folder run `python projects/pre-call/course_cases.py labels`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (labels)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `visible_labels` = `48`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    visible = [r for r in train if r["call_id"].endswith("-0")]
    print(len(visible), len(train) - len(visible))
    print(sum(r["subscribed_within_7d"] for r in visible))

</details>

<a id="lesson-15-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 15.3.1 / Steps 6–7 · Model and app · Why is the distance between ordered rating levels an extra assumption?</strong></p>

<a id="lesson-15-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Ordered ratings need a definition of distance between levels. Here there are just two labels for the event within seven days.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Here there are just two labels for the event within seven days.

The form accepts predictors only. The actual seven-day outcome is recorded later and cannot be supplied as a substitute for an input.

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

<a id="quiz-15-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `pred` to `[5, 4]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-3-1.md) · [Fresh retry](practice/15-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Ordered ratings need a definition of distance between levels. Here there are just two labels for the event within seven days.

**Check your understanding.** Why is the distance between ordered rating levels an extra assumption?

**Try it.** For ordered ratings 1 through 5, compare predicting 4 versus 1 when the reference is 5.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-3-1)

**You’re ready to continue when you can measure how far a prediction misses on an ordered rating scale** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.4 · Visualization for Model Evaluation](../04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation). There you will read a reliability plot by checking its two axes and the number of cases behind each point.

<!-- learning-navigation: start 15.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 12 of 22 in this chapter**
> 📍 Course step 287 of 579 · Current lesson 15.3.1
>
> **[Next → 15.4 Visualization for Model Evaluation](../04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation)**
>
> [← Previous · 15.3 Metrics for Other Tasks](README.md#metrics-for-other-tasks)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-3-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/figures/15-3-1.png)

<!-- learning-navigation: end 15.3.1 bottom -->
