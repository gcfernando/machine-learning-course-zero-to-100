<!-- node-id: 5.1.4; role: section -->
# Make constraints measurable

**By the end of this unit, you can turn a vague expectation into a measurable acceptance condition.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.1 Problem Definition](README.md#define-the-decision-before-fitting-a-model) → 5.1.4 Constraints and Assumptions

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.1 · Problem Definition](README.md#define-the-decision-before-fitting-a-model) introduces how to describe the user, action and deadline for a proposed prediction.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Make constraints measurable](#lesson-5-1-4-part-1) · [2. Work it out · Turn a vague expectation into a measurable acceptance condition](#lesson-5-1-4-part-2) · [3. Model and app · How can the count constraint be exercised without changing observations?](#lesson-5-1-4-part-3) · [Practice and answers](#lesson-5-1-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 6 of 16 in this chapter**
> 📍 Course step 82 of 579 · Current lesson 5.1.4
>
> **[Next → 5.1.5 Draw the prediction and label timeline](05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline)**
>
> [← Previous · 5.1.3 Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1-4)

<!-- learning-navigation: end 5.1.4 top -->

</details>

<a id="lesson-5-1-4-part-1"></a>

<p class="lesson-band"><strong>Section 5.1.4 / Steps 1–3 · Make constraints measurable</strong></p>

<a id="lesson-5-1-4-step-1"></a>

## 1. Introduction: build intuition

What would “fast enough” mean for a browser request?

Turn a constraint into a measurable boundary, such as a permitted integer range or maximum request delay.

<a id="lesson-5-1-4-step-2"></a>

## 2. What it is and why it matters

If an action is required within 100 milliseconds of submission, a daily batch cannot serve that decision. Batch prediction processes a collected set together; online prediction answers arriving requests. A batch may still suit tomorrow's planning. Specify the exact deadline, expected request rate, memory, budget, hardware and who needs an explanation.

Convert the limits into checks. At 40 requests per second with .05 seconds of service time each, a serial worker can handle at most 20 per second without batching or concurrency. Queueing and peak loads need measurement, not this arithmetic alone. A synthetic timing exercise establishes an interface contract, while real load testing must use the intended model and machine. Jurisdiction and use can impose additional rules, which require current assessment.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-1-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Turn service constraints into measurable targets before selecting an architecture. Include the load and timing conditions in each target.

<a id="lesson-5-1-4-part-2"></a>

<p class="lesson-band"><strong>Section 5.1.4 / Steps 4–5 · Work it out · Turn a vague expectation into a measurable acceptance condition</strong></p>

<a id="lesson-5-1-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Deadline 100 milliseconds. Measured 30,45,80,120. One violation: 120. Investigate load and queue.](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-1-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** What would “fast enough” mean for a browser request?

**Worked reasoning.** Specify which elapsed time to measure, a numerical limit and what fraction of requests must meet it.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.1.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>deadline_ms</code> | <code>100</code> |
| Line 2 · <code>measured_ms</code> | <code>[30, 45, 80, 120]</code> |
| Line 3 · <code>violations</code> | <code>[120]</code> |
| Terminal · final line | <code>serial capacity 20.0</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.4.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.4.py`.

```python
deadline_ms = 100
measured_ms = [30, 45, 80, 120]
violations = [value for value in measured_ms if value > deadline_ms]
print(violations)
print("serial capacity", 1/.05)
```

Expected output

```text
[120]
serial capacity 20.0
```

**Read the result.** Only 120 milliseconds exceeds the 100-millisecond limit. Separately, a worker taking 0.05 second per job could finish 1/0.05 = 20 jobs per second if it were always busy.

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

<a id="lesson-5-1-4-part-3"></a>

<p class="lesson-band"><strong>Section 5.1.4 / Steps 6–7 · Model and app · How can the count constraint be exercised without changing observations?</strong></p>

<a id="lesson-5-1-4-step-6"></a>

## 6. Show how to apply the concept to a model

Send a constructed negative count directly to the backend and check the validation response. Leave the CSV intact.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-1-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Turn a constraint into a measurable boundary, such as a permitted integer range or maximum request delay.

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

<a id="quiz-5-1-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use deadline 80 ms. Which requests violate it? Explain how an exactly 80 ms response is handled. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.4.md) · [Fresh retry](practice/5.1.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-1-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Turn a constraint into a measurable boundary, such as a permitted integer range or maximum request delay.

**Check your understanding.** How can the count constraint be exercised without changing observations?

**Try it.** Turn “the browser should be fast” into a constraint another learner could test.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-1-4)

**You’re ready to continue when you can turn a vague expectation into a measurable acceptance condition** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.1.5 · Draw the Prediction and Label Timeline](05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline). There you will draw a timeline separating decision time, outcome window and label availability.

<!-- learning-navigation: start 5.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 6 of 16 in this chapter**
> 📍 Course step 82 of 579 · Current lesson 5.1.4
>
> **[Next → 5.1.5 Draw the prediction and label timeline](05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline)**
>
> [← Previous · 5.1.3 Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1-4)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.4.png)

<!-- learning-navigation: end 5.1.4 bottom -->
