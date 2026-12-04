<!-- node-id: 5.2.6; role: section -->
# Build a dataset as it existed at prediction time

**By the end of this unit, you can reconstruct which values were available at a historical prediction time.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.2 Data Collection](README.md#collect-data-for-a-declared-observation) → 5.2.6 Build a Point-in-Time Dataset

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.2 · Data Collection](README.md#collect-data-for-a-declared-observation) introduces how to collect one row per opportunity with enough information to trace its source.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Build a dataset as it existed at prediction time](#lesson-5-2-6-part-1) · [2. Work it out · Reconstruct which values were available at a historical prediction time](#lesson-5-2-6-part-2) · [3. Model and app · How many training labels were available by January 8?](#lesson-5-2-6-part-3) · [Practice and answers](#lesson-5-2-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.2.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 14 of 16 in this chapter**
> 📍 Course step 90 of 579 · Current lesson 5.2.6
>
> **[Next → 5.2.7 Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage)**
>
> [← Previous · 5.2.5 Minimize data and control its use](05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-6)

<!-- learning-navigation: end 5.2.6 top -->

</details>

<a id="lesson-5-2-6-part-1"></a>

<p class="lesson-band"><strong>Section 5.2.6 / Steps 1–3 · Build a dataset as it existed at prediction time</strong></p>

<a id="lesson-5-2-6-step-1"></a>

## 1. Introduction: build intuition

Suppose a correction is published a day after the call. Which price could a model know on day ten?

Reconstruct the table as it was knowable at a historical cutoff before deriving features.

<a id="lesson-5-2-6-step-2"></a>

## 2. What it is and why it matters

A price event dated day eight arrives on day twelve. Although the event is earlier than prediction, the record was unavailable. A price dated day nine that arrived day nine is eligible. An as-of join selects the latest eligible event for each entity at the cutoff. Check event and arrival time, key, time zone and feature version.

Idempotent ingestion recognizes an already processed event ID and payload so a retry does not duplicate it. A repeated ID with changed bytes is a conflict or revision requiring an explicit rule. Preserve lineage and versions. Labels can arrive late or be revised after adjudication. Keep original prediction-time features frozen and report evaluation as of a declared label snapshot. The pre-call project requires labels to mature before later cohorts are used.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-2-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Use an as-of reconstruction for historical training whenever corrections or late arrivals can change what an operator knew.

<a id="lesson-5-2-6-part-2"></a>

<p class="lesson-band"><strong>Section 5.2.6 / Steps 4–5 · Work it out · Reconstruct which values were available at a historical prediction time</strong></p>

<a id="lesson-5-2-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

**Miniature example.**

![Prediction cutoff day 10. p1 event 8, arrival 12: exclude. p2 event 9, arrival 9: include. Latest eligible price 110.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.6.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-2-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose a correction is published a day after the call. Use this case to reconstruct which values were available at a historical prediction time.

**Worked reasoning.** For a replay of yesterday’s decision, choose the version available yesterday. Keep the correction for later uses.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.2.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>cutoff</code> | <code>10</code> |
| Line 2 · <code>prices</code> | <code>[[&#x27;p1&#x27;, 8, 12, 100], [&#x27;p2&#x27;, 9, 9, 110]]</code> |
| Line 4 · <code>latest</code> | <code>[&#x27;p2&#x27;, 9, 9, 110]</code> |
| Terminal · final line | <code>unique ingested 1</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.6.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.6.py`.

```python
cutoff = 10
prices = [("p1", 8, 12, 100), ("p2", 9, 9, 110)]
eligible = [row for row in prices if row[1] <= cutoff and row[2] <= cutoff]
latest = max(eligible, key=lambda row: row[1])
print(latest[0], latest[3])
seen = {}
for event in [prices[1], prices[1]]:
    if event[0] in seen:
        assert seen[event[0]] == event
    seen[event[0]] = event
print("unique ingested", len(seen))
```

Expected output

```text
p2 110
unique ingested 1
```

**Read the result.** Read the selected version alongside its value. Replaying a delivery leaves the unique ingestion count at one. A feature must also have arrived in time for the original decision.

<details markdown="1"><summary>Shared project comparison · timeline</summary>

**Hand check on the call records.** Choose January 8 as the simulated date when a forecast is issued. Even the earliest answer is released January 11, so zero outcomes are available. Five calls occurred on January 1; counts of opportunities and known outcomes are different series.

From the course folder run `python projects/pre-call/course_cases.py timeline`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timeline)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `known_outcomes_at_origin` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    cutoff_day = "2025-01-08"
    known = [r for r in train if r["label_available_at_utc"][:10] <= cutoff_day]
    print(len(known), min(r["label_available_at_utc"][:10] for r in train))

</details>

<a id="lesson-5-2-6-part-3"></a>

<p class="lesson-band"><strong>Section 5.2.6 / Steps 6–7 · Model and app · How many training labels were available by January 8?</strong></p>

<a id="lesson-5-2-6-step-6"></a>

## 6. Show how to apply the concept to a model

Zero under the specified ten-day delay, although the completed CSV now contains historical answers.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-2-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Reconstruct the table as it was knowable at a historical cutoff before deriving features.

Today's browser result is immediately available. Any report about its actual error must wait for the outcome window and reporting delay.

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

<a id="quiz-5-2-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Move cutoff to day twelve. Which event supplies the latest event-time price? Explain why arrival order differs. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.6.md) · [Fresh retry](practice/5.2.6.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-2-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Reconstruct the table as it was knowable at a historical cutoff before deriving features.

**Check your understanding.** How many training labels were available by January 8?

**Try it.** A corrected count for a January 1 call arrives January 3. May a replay of the original January 1 decision use the correction?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-2-6)

**You’re ready to continue when you can reconstruct which values were available at a historical prediction time** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.2.7 · Audit Labels and Annotation Quality](07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage). There you will check label quality by examining disagreements against the written rule.

<!-- learning-navigation: start 5.2.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 14 of 16 in this chapter**
> 📍 Course step 90 of 579 · Current lesson 5.2.6
>
> **[Next → 5.2.7 Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage)**
>
> [← Previous · 5.2.5 Minimize data and control its use](05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-6)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.6.png)

<!-- learning-navigation: end 5.2.6 bottom -->
