<!-- node-id: 5.1.5; role: section -->
# Draw the prediction and label timeline

**By the end of this unit, you can draw a timeline separating decision time, outcome window and label availability.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.1 Problem Definition](README.md#define-the-decision-before-fitting-a-model) → 5.1.5 Draw the Prediction and Label Timeline

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.1 · Problem Definition](README.md#define-the-decision-before-fitting-a-model) introduces how to describe the user, action and deadline for a proposed prediction.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Draw the prediction and label timeline](#lesson-5-1-5-part-1) · [2. Work it out · Draw a timeline separating decision time, outcome window and label availability](#lesson-5-1-5-part-2) · [3. Model and app · On which day can the evaluator use the January 1 event’s label?](#lesson-5-1-5-part-3) · [Practice and answers](#lesson-5-1-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.1.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 7 of 16 in this chapter**
> 📍 Course step 83 of 579 · Current lesson 5.1.5
>
> **[Next → 5.2 Collect data for a declared observation](../02-data-collection/README.md#collect-data-for-a-declared-observation)**
>
> [← Previous · 5.1.4 Make constraints measurable](04-make-constraints-measurable.md#make-constraints-measurable)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1-5)

<!-- learning-navigation: end 5.1.5 top -->

</details>

<a id="lesson-5-1-5-part-1"></a>

<p class="lesson-band"><strong>Section 5.1.5 / Steps 1–3 · Draw the prediction and label timeline</strong></p>

<a id="lesson-5-1-5-step-1"></a>

## 1. Introduction: build intuition

An outcome may already have occurred before the database reports it. What could the caller know before the call?

Give prediction, end of the observation window and label availability their own timestamps.

<a id="lesson-5-1-5-step-2"></a>

## 2. What it is and why it matters

Entity means the customer. An observation is one call opportunity. The pre-call project makes a prediction at the opportunity time. The outcome is subscription within seven days; the label is available ten days after prediction, allowing three days of reporting delay. A feature's event time and arrival time must both meet the cutoff. Call duration is known after the call and must be excluded.

A policy chooses whom to call. If subscription outcomes are observed only for called people, uncalled customers cannot silently be treated as negatives. Preserve action, pending outcome and unobserved status separately. Predicting subscription risk among past calls does not answer whether a call causes a subscription. That causal decision requires a design addressing intervention and selection.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-1-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Draw a timeline when an observation, decision and label become available on different dates.

<a id="lesson-5-1-5-part-2"></a>

<p class="lesson-band"><strong>Section 5.1.5 / Steps 4–5 · Work it out · Draw a timeline separating decision time, outcome window and label availability</strong></p>

<a id="lesson-5-1-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Prediction day 10. Subscription window ends 17. Label arrives day 20. Duration after call is forbidden.](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-1-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An outcome may already have occurred before the database reports it. Use this case to draw a timeline separating decision time, outcome window and label availability.

**Worked reasoning.** Mark the event and its reporting date separately before deciding which rows can train a model.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.1.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>cutoff</code> | <code>10</code> |
| Line 2 · <code>features</code> | <code>{&#x27;prior_contacts&#x27;: [8, 9], &#x27;call_duration&#x27;: [11, 11], &#x27;late_upload&#x27;: [8, 12]}</code> |
| Line 3 · <code>allowed</code> | <code>[&#x27;prior_contacts&#x27;]</code> |
| Terminal · final line | <code>outcome ends 17 label arrives 20</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.5.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.5.py`.

```python
cutoff = 10
features = {"prior_contacts": (8, 9), "call_duration": (11, 11), "late_upload": (8, 12)}
allowed = [name for name, (event, arrival) in features.items() if event <= cutoff and arrival <= cutoff]
print(allowed)
print("outcome ends", cutoff + 7, "label arrives", cutoff + 10)
```

Expected output

```text
['prior_contacts']
outcome ends 17 label arrives 20
```

**Read the result.** The outcome window closes on day 17 and the label arrives on day 20. A prediction made earlier can use the earlier-contact count. An event can have already happened while its label is still unavailable.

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

<a id="lesson-5-1-5-part-3"></a>

<p class="lesson-band"><strong>Section 5.1.5 / Steps 6–7 · Model and app · On which day can the evaluator use the January 1 event’s label?</strong></p>

<a id="lesson-5-1-5-step-6"></a>

## 6. Show how to apply the concept to a model

January 11. The seven-day outcome window and ten-day delivery delay are distinct.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-1-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Give prediction, end of the observation window and label availability their own timestamps.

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

<a id="quiz-5-1-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Move cutoff to day nine. Which features remain? State the outcome end and label availability. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.5.md) · [Fresh retry](practice/5.1.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-1-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Give prediction, end of the observation window and label availability their own timestamps.

**Check your understanding.** On which day can the evaluator use the January 1 event’s label?

**Try it.** Place a January 1 prediction, the end of its seven-day window and a January 11 label release on a timeline.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-1-5)

**You’re ready to continue when you can draw a timeline separating decision time, outcome window and label availability** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.2 · Data Collection](../02-data-collection/README.md#collect-data-for-a-declared-observation). There you will collect one row per opportunity with enough information to trace its source.

<!-- learning-navigation: start 5.1.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 7 of 16 in this chapter**
> 📍 Course step 83 of 579 · Current lesson 5.1.5
>
> **[Next → 5.2 Collect data for a declared observation](../02-data-collection/README.md#collect-data-for-a-declared-observation)**
>
> [← Previous · 5.1.4 Make constraints measurable](04-make-constraints-measurable.md#make-constraints-measurable)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1-5)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.5.png)

<!-- learning-navigation: end 5.1.5 bottom -->
