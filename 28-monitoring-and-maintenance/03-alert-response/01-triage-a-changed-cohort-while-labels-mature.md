<!-- node-id: 28.3.1; role: section -->
# Triage a changed cohort while labels mature

**By the end of this unit, you can report performance with its label maturity and coverage.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [28 Monitoring and Maintenance](../README.md#monitoring-and-maintenance) → [28.3 Alerting and Response](README.md#tie-alerts-to-an-owner-and-a-response) → 28.3.1 Triage Drift With Delayed Labels

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [28.3 · Alerting and Response](README.md#tie-alerts-to-an-owner-and-a-response) introduces how to choose a first investigation for a monitoring alert.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Triage a changed cohort while labels mature](#lesson-28-3-1-part-1) · [2. Work it out · Report performance with its label maturity and coverage](#lesson-28-3-1-part-2) · [3. Model and app · What can the team investigate while it waits for labels?](#lesson-28-3-1-part-3) · [Practice and answers](#lesson-28-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 9 of 12 in this chapter**
> 📍 Course step 452 of 579 · Current lesson 28.3.1
>
> **[Next → 28.4 Validate a replacement before promotion](../04-maintenance/README.md#validate-a-replacement-before-promotion)**
>
> [← Previous · 28.3 Tie alerts to an owner and a response](README.md#tie-alerts-to-an-owner-and-a-response)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-3-1)

<!-- learning-navigation: end 28.3.1 top -->

</details>

<a id="lesson-28-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 28.3.1 / Steps 1–3 · Triage a changed cohort while labels mature</strong></p>

<a id="lesson-28-3-1-step-1"></a>

## 1. Introduction: build intuition

If only ten of thirty outcomes are mature, calculate error on those ten and report ten of thirty covered. Would immediate retraining use the right evidence?

When recent outcomes have yet to arrive, inspect feature distributions and the release schedule first.

<a id="lesson-28-3-1-step-2"></a>

## 2. What it is and why it matters

A current cohort has a changed mean input value,but no mature labels on dayzero. At day16,some labels arrive;at day26,all96are available in the pre-call fixture. Keep each prediction frozen andevaluate only visible labels at each date. Compare coverage,calibration,error slices and action outcomes with valid reference cohorts.

An input shift with stable eventual performance can justify monitoring andsource investigation. A broken unit adapter can justify restoring the correct preprocessing version. Confirmed unacceptable behavior without a viable repair can justify retiring the system andusing an approved baseline. Any redesign informed by final outcomes requires fresh final evidence for the changed workflow.

**In the shared project.** Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

<a id="lesson-28-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Triage observable changes while waiting for outcomes and clearly mark partial coverage.

<a id="lesson-28-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 28.3.1 / Steps 4–5 · Work it out · Report performance with its label maturity and coverage</strong></p>

<a id="lesson-28-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

**Miniature example.**

![Day0:no mature labels. Day16:partial coverage. Day26:complete cohort. Decision follows valid evidence.](../../assets/figures/28-monitoring-and-maintenance/03-alert-response/figures/28.3.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-28-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If only ten of thirty outcomes are mature, calculate error on those ten and report ten of thirty covered. Use this case to report performance with its label maturity and coverage.

**Worked reasoning.** Do not silently fill the remaining labels with zeros.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 28.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>snapshots</code> | <code>[[0, 0, 5], [16, 35, 96], [26, 96, 96]]</code> |
| Terminal · final line | <code>26 96 0 evaluate labelled subset; report coverage</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.3.1.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/03-alert-response/examples/28.3.1.py`.

```python
snapshots = [(0,0,5),(16,35,96),(26,96,96)]
for day,known,total in snapshots:
    decision = "await labels" if known==0 else "evaluate labelled subset; report coverage"
    print(day,known,total-known,decision)
```

Expected output

```text
0 0 5 await labels
16 35 61 evaluate labelled subset; report coverage
26 96 0 evaluate labelled subset; report coverage
```

**Read the result.** On day 16, 35 outcomes are available and 61 are pending. Name the subset when reporting a score. On day 26 the same cohort finally has all 96 answers.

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

<a id="lesson-28-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 28.3.1 / Steps 6–7 · Model and app · What can the team investigate while it waits for labels?</strong></p>

<a id="lesson-28-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

When recent outcomes have yet to arrive, inspect feature distributions and the release schedule first. Recompute outcome metrics after maturity.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Recompute outcome metrics after maturity.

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

<a id="quiz-28-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Suppose day16has60labels instead. Report pending count andexplain whether comparison with a fully labelled reference is automatically unbiased. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.3.1.md) · [Fresh retry](practice/28.3.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.

<a id="lesson-28-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** When recent outcomes have yet to arrive, inspect feature distributions and the release schedule first. Recompute outcome metrics after maturity.

**Check your understanding.** What can the team investigate while it waits for labels?

**Try it.** Of 96 recent calls, 35 labels are mature. How would you label an error report for those calls?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-28-3-1)

**You’re ready to continue when you can report performance with its label maturity and coverage** on the closing exercise and explain how you checked your answer.

**Next unit.** [28.4 · Model Maintenance and Retraining](../04-maintenance/README.md#validate-a-replacement-before-promotion). There you will check both model quality and service compatibility before retraining or promotion.

<!-- learning-navigation: start 28.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 9 of 12 in this chapter**
> 📍 Course step 452 of 579 · Current lesson 28.3.1
>
> **[Next → 28.4 Validate a replacement before promotion](../04-maintenance/README.md#validate-a-replacement-before-promotion)**
>
> [← Previous · 28.3 Tie alerts to an owner and a response](README.md#tie-alerts-to-an-owner-and-a-response)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-3-1)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/03-alert-response/figures/28.3.1.png)

<!-- learning-navigation: end 28.3.1 bottom -->
