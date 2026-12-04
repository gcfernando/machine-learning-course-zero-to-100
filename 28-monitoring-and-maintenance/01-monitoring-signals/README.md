<!-- node-id: 28.1; role: topic -->
# Monitor data,decisions,outcomes and service together

**By the end of this unit, you can report how many predictions are actually covered by an outcome metric.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [28 Monitoring and Maintenance](../README.md#monitoring-and-maintenance) → 28.1 What to Monitor

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 28.1.1 | Section | [Score outcomes only when they are available](01-score-outcomes-only-when-they-are-available.md#score-outcomes-only-when-they-are-available) |
| 28.1.2 | Section | [Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause) |
| 28.1.3 | Section | [Monitor request reliability and resource use](03-monitor-request-reliability-and-resource-use.md#monitor-request-reliability-and-resource-use) |
| 28.1.4 | Section | [Match late outcomes to frozen prediction identities](04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [28 · Monitoring and Maintenance](../README.md#monitoring-and-maintenance) introduces how to separate immediately observable service signals from outcomes that arrive later.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Monitor data,decisions,outcomes and service together](#lesson-28-1-part-1) · [2. Work it out · Report how many predictions are actually covered by an outcome metric](#lesson-28-1-part-2) · [3. Model and app · Why give inputs, predictions, actions and outcomes distinct records?](#lesson-28-1-part-3) · [Practice and answers](#lesson-28-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 2 of 12 in this chapter**
> 📍 Course step 445 of 579 · Current lesson 28.1
>
> **[Next → 28.1.1 Score outcomes only when they are available](01-score-outcomes-only-when-they-are-available.md#score-outcomes-only-when-they-are-available)**
>
> [← Previous · 28 Monitoring and maintenance](../README.md#monitoring-and-maintenance)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-1)

<!-- learning-navigation: end 28.1 top -->

</details>

<a id="lesson-28-1-part-1"></a>

<p class="lesson-band"><strong>Topic 28.1 / Steps 1–3 · Monitor data,decisions,outcomes and service together</strong></p>

<a id="lesson-28-1-step-1"></a>

## 1. Introduction: build intuition

For five predictions with two observed outcomes, show two of five covered. Which signal would reveal a stopped label pipeline?

Separate input, prediction, action and delayed outcome records before calculating a success rate.

<a id="lesson-28-1-step-2"></a>

## 2. What it is and why it matters

The service can return valid predictions while outcome counts remain zero. Track inputs,schema errors,prediction volume,model version,action policy,latency and label coverage alongside eventual performance. State the time window,observation unit and metric denominator for every panel.

A proxy such as score distribution can trigger investigation before labels mature,but it cannot establish true error. Monitoring therefore follows a cohort from prediction to its label arrival rather than comparing arbitrary calendar totals. The local pre-call monitor replays the same frozen HTTP artifact and reports zero,partial and complete label coverage at declared dates.

**In the shared project.** Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

<a id="lesson-28-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Track input, decision, service and outcome signals independently so one cannot masquerade as another.

<a id="lesson-28-1-part-2"></a>

<p class="lesson-band"><strong>Topic 28.1 / Steps 4–5 · Work it out · Report how many predictions are actually covered by an outcome metric</strong></p>

<a id="lesson-28-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Six valid predictions. Four labels available. Coverage4/6. Two pending;two separate rejects.](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-28-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For five predictions with two observed outcomes, show two of five covered. Use this case to report how many predictions are actually covered by an outcome metric.

**Worked reasoning.** An error computed from those two is provisional for the larger group.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 28.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>counts</code> | <code>{&#x27;predictions&#x27;: 6, &#x27;labels&#x27;: 4, &#x27;invalid_inputs&#x27;: 2}</code> |
| Terminal · final line | <code>pending 2</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.1.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/01-monitoring-signals/examples/28.1.py`.

```python
counts = {"predictions":6,"labels":4,"invalid_inputs":2}
print("label coverage",counts["labels"]/counts["predictions"])
print("pending",counts["predictions"]-counts["labels"])
assert counts["labels"]<=counts["predictions"]
```

Expected output

```text
label coverage 0.6666666666666666
pending 2
```

**Read the result.** Two outcomes are pending. A coverage of two thirds tells the reader how much of the cohort can currently contribute to an outcome-based metric.

**Industrial IoT.** An industrial sensor can send temperatures in a new unit after a firmware change. Track the schema version and physical units along with the reading. A jump caused by a unit change calls for a contract correction.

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

<a id="lesson-28-1-part-3"></a>

<p class="lesson-band"><strong>Topic 28.1 / Steps 6–7 · Model and app · Why give inputs, predictions, actions and outcomes distinct records?</strong></p>

<a id="lesson-28-1-step-6"></a>

## 6. Show how to apply the concept to a model

Separate input, prediction, action and delayed outcome records before calculating a success rate.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Separate input, prediction, action and delayed outcome records before calculating a success rate.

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

<a id="quiz-28-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Only three labels have arrived. Recompute coverage and pending counts. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.1.md) · [Fresh retry](practice/28.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [28.1.1 Score outcomes only when they are available](01-score-outcomes-only-when-they-are-available.md)
- [28.1.2 Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md)
- [28.1.3 Monitor request reliability and resource use](03-monitor-request-reliability-and-resource-use.md)
- [28.1.4 Match late outcomes to frozen prediction identities](04-match-late-outcomes-to-frozen-prediction-identities.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.

<a id="lesson-28-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Separate input, prediction, action and delayed outcome records before calculating a success rate.

**Check your understanding.** Why give inputs, predictions, actions and outcomes distinct records?

**Try it.** Six predictions were served and only four outcomes have arrived. What should a dashboard show beside the current error?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-28-1)

**You’re ready to continue when you can report how many predictions are actually covered by an outcome metric** on the closing exercise and explain how you checked your answer.

**Next unit.** [28.1.1 · Model Performance Monitoring](01-score-outcomes-only-when-they-are-available.md#score-outcomes-only-when-they-are-available). There you will add a prediction to a performance metric after its outcome arrives.

<!-- learning-navigation: start 28.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 2 of 12 in this chapter**
> 📍 Course step 445 of 579 · Current lesson 28.1
>
> **[Next → 28.1.1 Score outcomes only when they are available](01-score-outcomes-only-when-they-are-available.md#score-outcomes-only-when-they-are-available)**
>
> [← Previous · 28 Monitoring and maintenance](../README.md#monitoring-and-maintenance)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-1)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.png)

<!-- learning-navigation: end 28.1 bottom -->
