<!-- node-id: 15.3; role: topic -->
# Metrics for Other Tasks

**By the end of this unit, you can define an error in the units of the actual prediction task.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → 15.3 Metrics for Other Tasks

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 15.3.1 | Section | [Measure Mistakes on Ordered Ratings](01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings) |

**Build on the parent lesson.** [15 · Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) introduces how to choose a measure that evaluates the part of a prediction system you care about.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Metrics for Other Tasks](#lesson-15-3-part-1) · [2. Work it out · Define an error in the units of the actual prediction task](#lesson-15-3-part-2) · [3. Model and app · Can you score boxes or search relevance from this subscription target?](#lesson-15-3-part-3) · [Practice and answers](#lesson-15-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 11 of 22 in this chapter**
> 📍 Course step 286 of 579 · Current lesson 15.3
>
> **[Next → 15.3.1 Measure Mistakes on Ordered Ratings](01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings)**
>
> [← Previous · 15.2.1 Check Regression Metric Edge Cases](../02-regression-metrics/01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-3)

<!-- learning-navigation: end 15.3 top -->

</details>

<a id="lesson-15-3-part-1"></a>

<p class="lesson-band"><strong>Topic 15.3 / Steps 1–3 · Metrics for Other Tasks</strong></p>

<a id="lesson-15-3-step-1"></a>

## 1. Introduction: build intuition

One wrong word, one misplaced recommendation and one inaccurate probability are different mistakes. How many relevant items appear in a shortlist?

Choose a metric that scores the output actually produced.

<a id="lesson-15-3-step-2"></a>

## 2. What it is and why it matters

A search query has three known relevant documents A,C,D. For each three-item list, intersect retrieved IDs with relevant IDs and divide by three. Recall at three depends on a declared relevant set and on judging completeness.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Choose a metric that scores the actual output object, such as a span, ranking or segmentation mask.

<a id="lesson-15-3-part-2"></a>

<p class="lesson-band"><strong>Topic 15.3 / Steps 4–5 · Work it out · Define an error in the units of the actual prediction task</strong></p>

<a id="lesson-15-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![retrieved = 'ABC' gives 0.667.](../../assets/figures/15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/figures/15-3.png)

Follow the input into the calculation. This recall ignores order inside the top three; reciprocal rank and discounted gain value earlier hits.

<a id="lesson-15-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One wrong word, one misplaced recommendation and one inaccurate probability are different mistakes. Use this case to define an error in the units of the actual prediction task.

**Worked reasoning.** Write the expected answer type before selecting a metric.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>retrieved</code> | <code>&#x27;ABC&#x27;</code> |
| Terminal · final line | <code>0.667</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/examples/15-3.py`. [Open the script](examples/15-3.py).

```python
retrieved = 'ABC'
print(round(len(set(retrieved)&set('ACD'))/3,3))
```

Expected output

```text
0.667
```

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-15-3-part-3"></a>

<p class="lesson-band"><strong>Topic 15.3 / Steps 6–7 · Model and app · Can you score boxes or search relevance from this subscription target?</strong></p>

<a id="lesson-15-3-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Choose a metric that scores the output actually produced. The call file lacks relevance judgments, boxes and ordered ratings.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

The call file lacks relevance judgments, boxes and ordered ratings.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-15-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `retrieved` to `'ACD'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-3.md) · [Fresh retry](practice/15-3.md). Move on when you can justify your output on a new case.

- [15.3.1 Measure Mistakes on Ordered Ratings](01-measure-mistakes-on-ordered-ratings.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-15-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Choose a metric that scores the output actually produced. The call file lacks relevance judgments, boxes and ordered ratings.

**Check your understanding.** Can you score boxes or search relevance from this subscription target?

**Try it.** Would a transcript, a ranked list and a subscription probability all use the same definition of an error?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-3)

**You’re ready to continue when you can define an error in the units of the actual prediction task** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.3.1 · Measure Mistakes on Ordered Ratings](01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings). There you will measure how far a prediction misses on an ordered rating scale.

<!-- learning-navigation: start 15.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 11 of 22 in this chapter**
> 📍 Course step 286 of 579 · Current lesson 15.3
>
> **[Next → 15.3.1 Measure Mistakes on Ordered Ratings](01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings)**
>
> [← Previous · 15.2.1 Check Regression Metric Edge Cases](../02-regression-metrics/01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-3)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/figures/15-3.png)

<!-- learning-navigation: end 15.3 bottom -->
