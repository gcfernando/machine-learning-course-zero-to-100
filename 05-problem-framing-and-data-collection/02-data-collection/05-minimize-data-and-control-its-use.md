<!-- node-id: 5.2.5; role: section -->
# Minimize data and control its use

**By the end of this unit, you can limit a dataset to the fields needed for a declared use.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.2 Data Collection](README.md#collect-data-for-a-declared-observation) → 5.2.5 Data Privacy, Security, and Governance

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.2 · Data Collection](README.md#collect-data-for-a-declared-observation) introduces how to collect one row per opportunity with enough information to trace its source.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Minimize data and control its use](#lesson-5-2-5-part-1) · [2. Work it out · Limit a dataset to the fields needed for a declared use](#lesson-5-2-5-part-2) · [3. Model and app · Why retain customer ID offline but omit it from the form?](#lesson-5-2-5-part-3) · [Practice and answers](#lesson-5-2-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 13 of 16 in this chapter**
> 📍 Course step 89 of 579 · Current lesson 5.2.5
>
> **[Next → 5.2.6 Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time)**
>
> [← Previous · 5.2.4 Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-5)

<!-- learning-navigation: end 5.2.5 top -->

</details>

<a id="lesson-5-2-5-part-1"></a>

<p class="lesson-band"><strong>Section 5.2.5 / Steps 1–3 · Minimize data and control its use</strong></p>

<a id="lesson-5-2-5-step-1"></a>

## 1. Introduction: build intuition

A prediction uses counts and channels. Does this model need a customer's name?

Collect only fields with an explicit use and keep audit identifiers out of the model payload.

<a id="lesson-5-2-5-step-2"></a>

## 2. What it is and why it matters

A count-based delivery rule can use order ID, item count and a cutoff without exposing contact details. Keep contact information in the operational system and restrict who can connect it to modeling records. Replacing a direct identifier with a reversible token is pseudonymization. Anonymization requires addressing reidentification risk and cannot be established by dropping a name alone.

Document purpose, applicable legal basis, access, retention, deletion and reuse. Consent is one possible legal basis whose applicability depends on the processing. GDPR, HIPAA and CCPA/CPRA have different scopes, people and organizations covered. The EU AI Act adds requirements according to roles and uses. These are jurisdiction-specific legal frameworks whose applicability needs assessment for the actual project. The toy check below verifies a field allowlist only.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-2-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Minimize fields at collection and at the API boundary. Retaining an identifier for a justified audit is a separate decision from using it as a feature.

<a id="lesson-5-2-5-part-2"></a>

<p class="lesson-band"><strong>Section 5.2.5 / Steps 4–5 · Work it out · Limit a dataset to the fields needed for a declared use</strong></p>

<a id="lesson-5-2-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Raw: order, count, name. Purpose: delivery risk. Allowlist order_id, items. Protected contact linkage separate.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-2-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A prediction uses counts and channels. Use this case to limit a dataset to the fields needed for a declared use.

**Worked reasoning.** Would adding a personal address improve traceability enough to justify collecting it? First identify the actual purpose, permitted access and retention need.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.2.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>record</code> | <code>{&#x27;order_id&#x27;: &#x27;A&#x27;, &#x27;items&#x27;: 2, &#x27;name&#x27;: &#x27;Fictional Customer&#x27;}</code> |
| Line 3 · <code>model_row</code> | <code>{&#x27;order_id&#x27;: &#x27;A&#x27;, &#x27;items&#x27;: 2}</code> |
| Terminal · final line | <code>[&#x27;items&#x27;, &#x27;order_id&#x27;]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.5.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.5.py`.

```python
record = {"order_id": "A", "items": 2, "name": "Fictional Customer"}
allowed = {"order_id", "items"}
model_row = {key: value for key,value in record.items() if key in allowed}
print(sorted(model_row))
assert "name" not in model_row
```

Expected output

```text
['items', 'order_id']
```

**Read the result.** Only the order ID and item count pass the allowlist. Inspect the exported field names to check whether a proposed extra field would reach the next stage.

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

<a id="lesson-5-2-5-part-3"></a>

<p class="lesson-band"><strong>Section 5.2.5 / Steps 6–7 · Model and app · Why retain customer ID offline but omit it from the form?</strong></p>

<a id="lesson-5-2-5-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Collect only fields with an explicit use and keep audit identifiers out of the model payload.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-2-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Collect only fields with an explicit use and keep audit identifiers out of the model payload.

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

<a id="quiz-5-2-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Add fictional email and phone fields. Show the allowlisted model keys and describe the separate access record needed. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.5.md) · [Fresh retry](practice/5.2.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-2-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Collect only fields with an explicit use and keep audit identifiers out of the model payload.

**Check your understanding.** Why retain customer ID offline but omit it from the form?

**Try it.** Does the browser need to send the customer’s identity to reproduce the current model prediction?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-2-5)

**You’re ready to continue when you can limit a dataset to the fields needed for a declared use** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.2.6 · Build a Point-in-Time Dataset](06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time). There you will reconstruct which values were available at a historical prediction time.

<!-- learning-navigation: start 5.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 13 of 16 in this chapter**
> 📍 Course step 89 of 579 · Current lesson 5.2.5
>
> **[Next → 5.2.6 Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time)**
>
> [← Previous · 5.2.4 Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-5)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.5.png)

<!-- learning-navigation: end 5.2.5 bottom -->
