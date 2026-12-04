<!-- node-id: 28.4; role: topic -->
# Validate a replacement before promotion

**By the end of this unit, you can check both model quality and service compatibility before retraining or promotion.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [28 Monitoring and Maintenance](../README.md#monitoring-and-maintenance) → 28.4 Model Maintenance and Retraining

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [28 · Monitoring and Maintenance](../README.md#monitoring-and-maintenance) introduces how to separate immediately observable service signals from outcomes that arrive later.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Validate a replacement before promotion](#lesson-28-4-part-1) · [2. Work it out · Check both model quality and service compatibility before retraining or promotion](#lesson-28-4-part-2) · [3. Model and app · Which outcome records should the current and proposed model share in a comparison?](#lesson-28-4-part-3) · [Practice and answers](#lesson-28-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 10 of 12 in this chapter**
> 📍 Course step 453 of 579 · Current lesson 28.4
>
> **[Next → 28.5 Draw a dashboard with honest denominators](../05-visualization/README.md#draw-a-dashboard-with-honest-denominators)**
>
> [← Previous · 28.3.1 Triage a changed cohort while labels mature](../03-alert-response/01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-4)

<!-- learning-navigation: end 28.4 top -->

</details>

<a id="lesson-28-4-part-1"></a>

<p class="lesson-band"><strong>Topic 28.4 / Steps 1–3 · Validate a replacement before promotion</strong></p>

<a id="lesson-28-4-step-1"></a>

## 1. Introduction: build intuition

A candidate improves a test score but rejects a previously valid blank. When should a refreshed model replace the current one?

Compare a proposed replacement against the approved model on the same mature records.

<a id="lesson-28-4-step-2"></a>

## 2. What it is and why it matters

Scheduled,triggered or continual retraining can consume new data,but each candidate must satisfy fresh split,data-contract,calibration,policy andoperational checks. Keep the current version available for rollback andrecord artifact/schema lineage.

Feedback loops can bias future fitting data because the current policy determines exposure or observed labels. Versioned acquisition andindependent audit data help identify that selection. A challenger needs a declared decision rule andevaluation plan before opening fresh final outcomes. Retirement includes downstream contracts,owners,retention andsafe fallbacks. The tiny rule promotes only when both a development utility gate andvalid contract pass.

**In the shared project.** Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

<a id="lesson-28-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Evaluate replacement compatibility as well as predictive or utility improvements before promotion.

<a id="lesson-28-4-part-2"></a>

<p class="lesson-band"><strong>Topic 28.4 / Steps 4–5 · Work it out · Check both model quality and service compatibility before retraining or promotion</strong></p>

<a id="lesson-28-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![Candidate contract passes. Development utility gain2. Latency80ms<=100. Promote only after all gates.](../../assets/figures/28-monitoring-and-maintenance/04-maintenance/figures/28.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-28-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A candidate improves a test score but rejects a previously valid blank. Use this case to check both model quality and service compatibility before retraining or promotion.

**Worked reasoning.** Replay the contract tests as well as the evaluation metric before promotion.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 28.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>candidate</code> | <code>{&#x27;contract_ok&#x27;: True, &#x27;utility_gain&#x27;: 2, &#x27;latency_ms&#x27;: 80}</code> |
| Line 2 · <code>promote</code> | <code>True</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.4.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/04-maintenance/examples/28.4.py`.

```python
candidate = {"contract_ok":True,"utility_gain":2.,"latency_ms":80}
promote = candidate["contract_ok"] and candidate["utility_gain"]>=1 and candidate["latency_ms"]<=100
print(promote)
```

Expected output

```text
True
```

**Read the result.** The candidate passes the contract check, improves utility by two units and responds in 80 milliseconds. Changing any one of these values can reverse the promotion decision.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-28-4-part-3"></a>

<p class="lesson-band"><strong>Topic 28.4 / Steps 6–7 · Model and app · Which outcome records should the current and proposed model share in a comparison?</strong></p>

<a id="lesson-28-4-step-6"></a>

## 6. Show how to apply the concept to a model

Compare a proposed replacement against the approved model on the same mature records. Keep threshold effects separate from probability error.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Keep threshold effects separate from probability error.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="quiz-28-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Set latency150ms. Is promotion allowed by the same gate? Explain the trade-off. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.4.md) · [Fresh retry](practice/28.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-28-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare a proposed replacement against the approved model on the same mature records. Keep threshold effects separate from probability error.

**Check your understanding.** Which outcome records should the current and proposed model share in a comparison?

**Try it.** A replacement improves Brier score but breaks validation for null counts. Does it meet the existing deployment contract?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-28-4)

**You’re ready to continue when you can check both model quality and service compatibility before retraining or promotion** on the closing exercise and explain how you checked your answer.

**Next unit.** [28.5 · Visualization for Monitoring](../05-visualization/README.md#draw-a-dashboard-with-honest-denominators). There you will explain changes in a dashboard as new outcomes become available.

<!-- learning-navigation: start 28.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 10 of 12 in this chapter**
> 📍 Course step 453 of 579 · Current lesson 28.4
>
> **[Next → 28.5 Draw a dashboard with honest denominators](../05-visualization/README.md#draw-a-dashboard-with-honest-denominators)**
>
> [← Previous · 28.3.1 Triage a changed cohort while labels mature](../03-alert-response/01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-4)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/04-maintenance/figures/28.4.png)

<!-- learning-navigation: end 28.4 bottom -->
