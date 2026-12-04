<!-- node-id: 5.2.1; role: section -->
# Identify source formats and acquisition limits

**By the end of this unit, you can check that changing the delivery format preserves the meaning of each record.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.2 Data Collection](README.md#collect-data-for-a-declared-observation) → 5.2.1 Data Sources

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.2 · Data Collection](README.md#collect-data-for-a-declared-observation) introduces how to collect one row per opportunity with enough information to trace its source.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Identify source formats and acquisition limits](#lesson-5-2-1-part-1) · [2. Work it out · Check that changing the delivery format preserves the meaning of each record](#lesson-5-2-1-part-2) · [3. Model and app · How does an empty CSV count travel in JSON?](#lesson-5-2-1-part-3) · [Practice and answers](#lesson-5-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 9 of 16 in this chapter**
> 📍 Course step 85 of 579 · Current lesson 5.2.1
>
> **[Next → 5.2.2 Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage)**
>
> [← Previous · 5.2 Collect data for a declared observation](README.md#collect-data-for-a-declared-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-1)

<!-- learning-navigation: end 5.2.1 top -->

</details>

<a id="lesson-5-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 5.2.1 / Steps 1–3 · Identify source formats and acquisition limits</strong></p>

<a id="lesson-5-2-1-step-1"></a>

## 1. Introduction: build intuition

A list of three calls arrives inside one message. Where does a field come from?

Different formats can encode the same fact differently.

<a id="lesson-5-2-1-step-2"></a>

## 2. What it is and why it matters

A CSV table is structured data with named columns. A JSON API response is semi-structured and may nest records. Notes, pictures and recorded calls are unstructured inputs whose useful representation needs another step. A sensor can provide a stream; a database can provide a dated snapshot. Vendors and public datasets can impose acquisition and reuse terms.

The mock API below returns two orders locally. Inspect its schema before converting it. For scraping, review site terms, permission and robots.txt before acquisition, and minimize request load. A robots directive expresses crawler guidance; it does not itself settle permission or copyright. This course's fictional fixtures require no live credentials or scraping.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Inspect the source contract before converting CSV or JSON into rows. Nested records and missing fields can change the number of observations.

<a id="lesson-5-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 5.2.1 / Steps 4–5 · Work it out · Check that changing the delivery format preserves the meaning of each record</strong></p>

<a id="lesson-5-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Mock API JSON. orders key contains list. Rows A=2, B=4. Extracted counts [2,4].](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A list of three calls arrives inside one message. Use this case to check that changing the delivery format preserves the meaning of each record.

**Worked reasoning.** Count the opportunities inside the message. One delivery is not necessarily one opportunity.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>payload</code> | <code>&#x27;{&quot;orders&quot;:[{&quot;id&quot;:&quot;A&quot;,&quot;items&quot;:2},{&quot;id&quot;:&quot;B&quot;,&quot;items&quot;:4}]}&#x27;</code> |
| Line 3 · <code>orders</code> | <code>[{&#x27;id&#x27;: &#x27;A&#x27;, &#x27;items&#x27;: 2}, {&#x27;id&#x27;: &#x27;B&#x27;, &#x27;items&#x27;: 4}]</code> |
| Terminal · final line | <code>[2, 4]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.1.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.1.py`.

```python
import json
payload = '{"orders":[{"id":"A","items":2},{"id":"B","items":4}]}'
orders = json.loads(payload)["orders"]
assert all(set(row) == {"id", "items"} for row in orders)
print([row["items"] for row in orders])
```

Expected output

```text
[2, 4]
```

**Read the result.** The extracted counts are 2 and 4, in source order. The outer JSON object describes the response; its orders list contains the observations to turn into rows.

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

<a id="lesson-5-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 5.2.1 / Steps 6–7 · Model and app · How does an empty CSV count travel in JSON?</strong></p>

<a id="lesson-5-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Different formats can encode the same fact differently. Map the source fields to a typed request explicitly.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Map the source fields to a typed request explicitly.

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

<a id="quiz-5-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change B to five items. Show the extracted list and explain which structure owns the rows. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.1.md) · [Fresh retry](practice/5.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Different formats can encode the same fact differently. Map the source fields to a typed request explicitly.

**Check your understanding.** How does an empty CSV count travel in JSON?

**Try it.** A supplier changes from CSV rows to a JSON response containing a list of opportunities. Which invariant should you check after parsing?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-2-1)

**You’re ready to continue when you can check that changing the delivery format preserves the meaning of each record** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.2.2 · Data Storage and Management](02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage). There you will identify the exact data version used for a training run.

<!-- learning-navigation: start 5.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 9 of 16 in this chapter**
> 📍 Course step 85 of 579 · Current lesson 5.2.1
>
> **[Next → 5.2.2 Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage)**
>
> [← Previous · 5.2 Collect data for a declared observation](README.md#collect-data-for-a-declared-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-1)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.1.png)

<!-- learning-navigation: end 5.2.1 bottom -->
