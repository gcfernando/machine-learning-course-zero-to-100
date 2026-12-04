<!-- node-id: 5.2; role: topic -->
# Collect data for a declared observation

**By the end of this unit, you can collect one row per opportunity with enough information to trace its source.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → 5.2 Data Collection

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 5.2.1 | Section | [Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits) |
| 5.2.2 | Section | [Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage) |
| 5.2.3 | Section | [Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels) |
| 5.2.4 | Section | [Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells) |
| 5.2.5 | Section | [Minimize data and control its use](05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use) |
| 5.2.6 | Section | [Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time) |
| 5.2.7 | Section | [Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage) |
| 5.2.8 | Section | [Join tables while keeping one row per order](08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5 · Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) introduces how to recognize fields that would give a pre-call prediction information from the future.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Collect data for a declared observation](#lesson-5-2-part-1) · [2. Work it out · Collect one row per opportunity with enough information to trace its source](#lesson-5-2-part-2) · [3. Model and app · How can 388 records describe only 384 usable calls?](#lesson-5-2-part-3) · [Practice and answers](#lesson-5-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 8 of 16 in this chapter**
> 📍 Course step 84 of 579 · Current lesson 5.2
>
> **[Next → 5.2.1 Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits)**
>
> [← Previous · 5.1.5 Draw the prediction and label timeline](../01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2)

<!-- learning-navigation: end 5.2 top -->

</details>

<a id="lesson-5-2-part-1"></a>

<p class="lesson-band"><strong>Topic 5.2 / Steps 1–3 · Collect data for a declared observation</strong></p>

<a id="lesson-5-2-step-1"></a>

## 1. Introduction: build intuition

Which data can answer the question you have defined?

Reconcile collected source rows with accepted events before discussing the size of the dataset.

<a id="lesson-5-2-step-2"></a>

## 2. What it is and why it matters

For each order, collect its identifier, submission time, features known at submission, later delivery and any action taken. A table needs a contract stating one row's meaning, field types, units, allowed blanks and identity rules. The same number in two records does not make them duplicates.

Data collection includes choosing people or events to observe. Historical users who received a service may differ from future eligible users. Document who is absent and why. Preserve an immutable raw copy, then create checked derivatives with versioned lineage. Begin with a small sample you can inspect row by row. The next sections turn these ideas into concrete source, storage, labeling and quality decisions.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Decide what one collected record represents before choosing a storage format or deduplication key.

<a id="lesson-5-2-part-2"></a>

<p class="lesson-band"><strong>Topic 5.2 / Steps 4–5 · Work it out · Collect one row per opportunity with enough information to trace its source</strong></p>

<a id="lesson-5-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| malformed-1 | yesterday | blank | phone | 2025-01-11 |
| malformed-2 | 2025-01-01 | -3 | phone | 2025-01-11 |

The first event appears twice with the same ID. The last two records violate different field rules.

![The audit reconciles all incoming records](../../assets/figures/pre-call/intake.png)

*The audit reconciles all incoming records.*

**Miniature example.**

![Observation: submitted order. A has 2 items. B has 2 items. Two distinct IDs: retain both.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two calls look identical in count and channel. Use this case to collect one row per opportunity with enough information to trace its source.

**Worked reasoning.** Could deleting one discard a distinct event? Preserve each call ID so records can be distinguished before deduplication.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>rows</code> | <code>[{&#x27;order_id&#x27;: &#x27;A&#x27;, &#x27;items&#x27;: 2}, {&#x27;order_id&#x27;: &#x27;B&#x27;, &#x27;items&#x27;: 2}]</code> |
| Line 2 · <code>ids</code> | <code>[&#x27;A&#x27;, &#x27;B&#x27;]</code> |
| Terminal · final line | <code>2 2</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.py`.

```python
rows = [{"order_id": "A", "items": 2}, {"order_id": "B", "items": 2}]
ids = [row["order_id"] for row in rows]
print(len(rows), len(set(ids)))
assert len(ids) == len(set(ids))
```

Expected output

```text
2 2
```

**Read the result.** Two distinct order identifiers survive even though their item counts agree. Decide what identifies one observation before removing repeated values.

**ETL and ELT.** For ETL, validate units and convert centimetres to metres before loading the analysis table. For ELT, load the raw snapshot first and transform it into a versioned analysis table afterward. Preserve enough provenance to reproduce a corrected conversion.

<details markdown="1"><summary>Shared project comparison · intake</summary>

**Hand check on the call records.** Keep one copy of the replay. Put the unparseable date and negative count in the rejection report. Reconcile all 388 source rows as 384 accepted + 2 replays + 2 rejected.

From the course folder run `python projects/pre-call/course_cases.py intake`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (intake)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `disposition` = `{"accepted": 384, "duplicate": 2, "quarantine": 2}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from collections import Counter
    from contract import clean
    from orientation import read_calls
    accepted, audit, rejected = clean(read_calls())
    print(len(accepted), Counter(row["status"] for row in audit), len(rejected))

</details>

<a id="lesson-5-2-part-3"></a>

<p class="lesson-band"><strong>Topic 5.2 / Steps 6–7 · Model and app · How can 388 records describe only 384 usable calls?</strong></p>

<a id="lesson-5-2-step-6"></a>

## 6. Show how to apply the concept to a model

Two repeat already recorded events, and two have invalid input. Each source row receives an audit disposition.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Reconcile collected source rows with accepted events before discussing the size of the dataset.

The form submits one new opportunity. Offline deduplication uses event IDs in the source file; the scoring form needs only its two inputs.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-5-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Add a third row C with two items. Should it survive the identity check? Explain. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.md) · [Fresh retry](practice/5.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [5.2.1 Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md)
- [5.2.2 Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md)
- [5.2.3 Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md)
- [5.2.4 Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md)
- [5.2.5 Minimize data and control its use](05-minimize-data-and-control-its-use.md)
- [5.2.6 Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md)
- [5.2.7 Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md)
- [5.2.8 Join tables while keeping one row per order](08-join-tables-while-keeping-one-row-per-order.md)

<a id="lesson-5-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Reconcile collected source rows with accepted events before discussing the size of the dataset.

**Check your understanding.** How can 388 records describe only 384 usable calls?

**Try it.** Two customers both have one earlier contact and email as their channel. What would let you keep their opportunities distinct?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-2)

**You’re ready to continue when you can collect one row per opportunity with enough information to trace its source** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.2.1 · Data Sources](01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits). There you will check that changing the delivery format preserves the meaning of each record.

<!-- learning-navigation: start 5.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 8 of 16 in this chapter**
> 📍 Course step 84 of 579 · Current lesson 5.2
>
> **[Next → 5.2.1 Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits)**
>
> [← Previous · 5.1.5 Draw the prediction and label timeline](../01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.png)

<!-- learning-navigation: end 5.2 bottom -->
