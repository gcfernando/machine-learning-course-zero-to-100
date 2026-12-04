<!-- node-id: 5.2.4; role: section -->
# Audit quality beyond missing cells

**By the end of this unit, you can distinguish a missing, invalid or duplicated value when checking quality.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.2 Data Collection](README.md#collect-data-for-a-declared-observation) → 5.2.4 Data Quality Dimensions

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.2 · Data Collection](README.md#collect-data-for-a-declared-observation) introduces how to collect one row per opportunity with enough information to trace its source.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Audit quality beyond missing cells](#lesson-5-2-4-part-1) · [2. Work it out · Distinguish a missing, invalid or duplicated value when checking quality](#lesson-5-2-4-part-2) · [3. Model and app · Which defective record would a blank-cell check overlook?](#lesson-5-2-4-part-3) · [Practice and answers](#lesson-5-2-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 12 of 16 in this chapter**
> 📍 Course step 88 of 579 · Current lesson 5.2.4
>
> **[Next → 5.2.5 Minimize data and control its use](05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use)**
>
> [← Previous · 5.2.3 Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-4)

<!-- learning-navigation: end 5.2.4 top -->

</details>

<a id="lesson-5-2-4-part-1"></a>

<p class="lesson-band"><strong>Section 5.2.4 / Steps 1–3 · Audit quality beyond missing cells</strong></p>

<a id="lesson-5-2-4-step-1"></a>

## 1. Introduction: build intuition

A blank count and a negative count both deserve inspection. Is a complete table accurate?

Test ranges, identifiers, times and repeat events in addition to counting missing cells.

<a id="lesson-5-2-4-step-2"></a>

## 2. What it is and why it matters

A count of minus one is present but invalid for this contract. Two records can disagree about a unit. A stale address can be validly formatted yet inaccurate today. Quality includes accuracy, completeness, consistency, timeliness, validity and uniqueness. Report these dimensions separately because one high percentage can conceal a serious failure.

Representativeness asks whether observations cover the deployment population. If rural orders are absent, perfect checks on urban data say little about rural service. Count rare cases and document acquisition costs before claiming adequate coverage. Verify field values against sources when accuracy matters; a type check alone can only establish conformance.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-2-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Check identity, validity, timeliness and consistency in addition to missingness during intake.

<a id="lesson-5-2-4-part-2"></a>

<p class="lesson-band"><strong>Section 5.2.4 / Steps 4–5 · Work it out · Distinguish a missing, invalid or duplicated value when checking quality</strong></p>

<a id="lesson-5-2-4-step-4"></a>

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

![4 raw reports. 1 missing count. 1 negative count. 1 repeated ID.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-2-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A blank count and a negative count both deserve inspection. Use this case to distinguish a missing, invalid or duplicated value when checking quality.

**Worked reasoning.** The blank denotes missing history. A negative violates the allowed range. They need different handling.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.2.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>rows</code> | <code>[[&#x27;A&#x27;, 2], [&#x27;B&#x27;, None], [&#x27;C&#x27;, -1], [&#x27;A&#x27;, 2]]</code> |
| Terminal · final line | <code>repeated IDs 1</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.4.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.4.py`.

```python
rows = [("A", 2), ("B", None), ("C", -1), ("A", 2)]
print("raw", len(rows))
print("missing", sum(value is None for key,value in rows))
print("invalid", sum(value is not None and value < 0 for key,value in rows))
print("repeated IDs", len(rows)-len({key for key,value in rows}))
```

Expected output

```text
raw 4
missing 1
invalid 1
repeated IDs 1
```

**Read the result.** Start with four raw records. The checks find a missing value, an invalid value and a repeated ID. These counts describe different conditions and can overlap on one row.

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

<a id="lesson-5-2-4-part-3"></a>

<p class="lesson-band"><strong>Section 5.2.4 / Steps 6–7 · Model and app · Which defective record would a blank-cell check overlook?</strong></p>

<a id="lesson-5-2-4-step-6"></a>

## 6. Show how to apply the concept to a model

A negative prior-contact count is nonblank yet invalid. The intake rules quarantine it.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-2-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Test ranges, identifiers, times and repeat events in addition to counting missing cells.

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

<a id="quiz-5-2-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Add D=0. Report raw, missing, invalid and repeated IDs. Explain the zero. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.4.md) · [Fresh retry](practice/5.2.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-2-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Test ranges, identifiers, times and repeat events in addition to counting missing cells.

**Check your understanding.** Which defective record would a blank-cell check overlook?

**Try it.** A contact count is −1 and a second count is blank. Which problems would a simple null-count report miss?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-2-4)

**You’re ready to continue when you can distinguish a missing, invalid or duplicated value when checking quality** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.2.5 · Data Privacy, Security, and Governance](05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use). There you will limit a dataset to the fields needed for a declared use.

<!-- learning-navigation: start 5.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 12 of 16 in this chapter**
> 📍 Course step 88 of 579 · Current lesson 5.2.4
>
> **[Next → 5.2.5 Minimize data and control its use](05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use)**
>
> [← Previous · 5.2.3 Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-4)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.4.png)

<!-- learning-navigation: end 5.2.4 bottom -->
