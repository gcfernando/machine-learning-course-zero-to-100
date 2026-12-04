<!-- node-id: 5.2.2; role: section -->
# Keep version, metadata and lineage

**By the end of this unit, you can identify the exact data version used for a training run.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.2 Data Collection](README.md#collect-data-for-a-declared-observation) → 5.2.2 Data Storage and Management

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.2 · Data Collection](README.md#collect-data-for-a-declared-observation) introduces how to collect one row per opportunity with enough information to trace its source.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Keep version, metadata and lineage](#lesson-5-2-2-part-1) · [2. Work it out · Identify the exact data version used for a training run](#lesson-5-2-2-part-2) · [3. Model and app · Which version should accompany a screenshot of a result?](#lesson-5-2-2-part-3) · [Practice and answers](#lesson-5-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 10 of 16 in this chapter**
> 📍 Course step 86 of 579 · Current lesson 5.2.2
>
> **[Next → 5.2.3 Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels)**
>
> [← Previous · 5.2.1 Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-2)

<!-- learning-navigation: end 5.2.2 top -->

</details>

<a id="lesson-5-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 5.2.2 / Steps 1–3 · Keep version, metadata and lineage</strong></p>

<a id="lesson-5-2-2-step-1"></a>

## 1. Introduction: build intuition

Could you identify the exact raw input used by an experiment?

Track provenance at both ends: the generator and raw data on one side, saved numerical parameters and version on the other.

<a id="lesson-5-2-2-step-2"></a>

## 2. What it is and why it matters

Record source, owner, collection date, units, row contract and a checksum. The checksum changes when file bytes change, including line endings. A versioned transformation links an immutable raw snapshot to a derived table. A catalog makes those records discoverable. A dataset datasheet records population, collection, uses and limits.

Local folders suit these small exercises. Object stores hold named blobs; relational databases support transactions and queries; warehouses organize analytics; lakes retain varied raw formats; lakehouses add managed table structures over lake storage. DVC can track data artifacts alongside code, lakeFS versions object-store data, and Delta Lake supplies versioned table transactions. Tool choice depends on access, scale and update semantics. A copied filename alone does not establish lineage.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Record version and lineage at ingestion so later training and scoring discrepancies can be traced to a particular source.

<a id="lesson-5-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 5.2.2 / Steps 4–5 · Work it out · Identify the exact data version used for a training run</strong></p>

<a id="lesson-5-2-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Raw snapshot version v1. Source and owner recorded. SHA256 of raw bytes. Derived version links back to v1.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two CSV exports have the same name. Use this case to identify the exact data version used for a training run.

**Worked reasoning.** Compare a fingerprint of their contents and retain the version used for training so a later result can be reproduced.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.2.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>synthetic-v1 1</code> |
| Terminal · final line | <code>False</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.2.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.2.py`.

```python
import hashlib
raw = b"id,items\nA,2\n"
metadata = {"source": "synthetic-v1", "owner": "course", "rows": 1,
            "sha256": hashlib.sha256(raw).hexdigest()}
print(metadata["source"], metadata["rows"])
print(hashlib.sha256(raw).hexdigest() == metadata["sha256"])
print(hashlib.sha256(raw.replace(b"A,2", b"A,3")).hexdigest() == metadata["sha256"])
```

Expected output

```text
synthetic-v1 1
True
False
```

**Read the result.** The two comparisons have different outcomes because a fingerprint depends on the exact bytes. Keep the version and its fingerprint together so a later run can identify which input it used.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-5-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 5.2.2 / Steps 6–7 · Model and app · Which version should accompany a screenshot of a result?</strong></p>

<a id="lesson-5-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

Record the returned model version and the exact input. Add the source-data fingerprint when reproducing training.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Track provenance at both ends: the generator and raw data on one side, saved numerical parameters and version on the other.

The service verifies the saved model at startup. The version in a successful response identifies the approved artifact used for this request.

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

<a id="quiz-5-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change the derived count to four. Does it retain the original raw checksum? Explain what record should connect the two. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.2.md) · [Fresh retry](practice/5.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Track provenance at both ends: the generator and raw data on one side, saved numerical parameters and version on the other.

**Check your understanding.** Which version should accompany a screenshot of a result?

**Try it.** Two CSV files have the same name but different bytes. What should the training record retain to identify the input?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-2-2)

**You’re ready to continue when you can identify the exact data version used for a training run** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.2.3 · Data Labeling and Annotation](03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels). There you will apply one written outcome definition consistently when assigning labels.

<!-- learning-navigation: start 5.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 10 of 16 in this chapter**
> 📍 Course step 86 of 579 · Current lesson 5.2.2
>
> **[Next → 5.2.3 Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels)**
>
> [← Previous · 5.2.1 Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-2)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.2.png)

<!-- learning-navigation: end 5.2.2 bottom -->
