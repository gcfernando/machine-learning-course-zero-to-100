<!-- node-id: 28.1.1; role: section -->
# Score outcomes only when they are available

**By the end of this unit, you can add a prediction to a performance metric after its outcome arrives.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [28 Monitoring and Maintenance](../README.md#monitoring-and-maintenance) → [28.1 What to Monitor](README.md#monitor-datadecisionsoutcomes-and-service-together) → 28.1.1 Model Performance Monitoring

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [28.1 · What to Monitor](README.md#monitor-datadecisionsoutcomes-and-service-together) introduces how to report how many predictions are actually covered by an outcome metric.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Score outcomes only when they are available](#lesson-28-1-1-part-1) · [2. Work it out · Add a prediction to a performance metric after its outcome arrives](#lesson-28-1-1-part-2) · [3. Model and app · What is the denominator of known outcomes on January 8?](#lesson-28-1-1-part-3) · [Practice and answers](#lesson-28-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 3 of 12 in this chapter**
> 📍 Course step 446 of 579 · Current lesson 28.1.1
>
> **[Next → 28.1.2 Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause)**
>
> [← Previous · 28.1 Monitor data,decisions,outcomes and service together](README.md#monitor-datadecisionsoutcomes-and-service-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-1-1)

<!-- learning-navigation: end 28.1.1 top -->

</details>

<a id="lesson-28-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 28.1.1 / Steps 1–3 · Score outcomes only when they are available</strong></p>

<a id="lesson-28-1-1-step-1"></a>

## 1. Introduction: build intuition

A score of 0.3 paired later with a zero contributes 0.09 squared error. What does an interim Brier score describe?

As of January 8 none of the first training calls has a released outcome.

<a id="lesson-28-1-1-step-2"></a>

## 2. What it is and why it matters

Frozen probabilities[.2,.8,.6,.4] and available labels[0,1,1,0] give squared errors.04,.04,.16,.16. Their mean is.1. Pending cases supply no scored outcome and must remain outside that denominator. Show coverage beside the metric.

Report slices when sample counts support them and investigate systematic label delays. A biased labeled subset can produce a misleading interim score. Distinguish pending labels expected later from permanently unobserved outcomes determined by the action policy. Preserve the prediction made at the original cutoff so a later model cannot overwrite the evaluated score.

**In the shared project.** Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

<a id="lesson-28-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Score saved predictions only after the appropriate event label matures.

<a id="lesson-28-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 28.1.1 / Steps 4–5 · Work it out · Add a prediction to a performance metric after its outcome arrives</strong></p>

<a id="lesson-28-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

**Miniature example.**

![Frozen probabilities.2,.8,.6,.4. Available labels0,1,1,0. Squared errors.04,.04,.16,.16. Brier.1 on4labelled cases.](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-28-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A score of 0.3 paired later with a zero contributes 0.09 squared error. Use this case to add a prediction to a performance metric after its outcome arrives.

**Worked reasoning.** Before the outcome arrives there is no observed error for that call.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 28.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>probabilities</code> | <code>[0.2, 0.8, 0.6, 0.4]</code> |
| Line 3 · <code>errors</code> | <code>[0.04, 0.04, 0.16, 0.16]</code> |
| Terminal · final line | <code>0.1 on 4 labelled cases</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.1.1.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/01-monitoring-signals/examples/28.1.1.py`.

```python
probabilities = [.2,.8,.6,.4]
labels = [0,1,1,0]
errors = [(p-y)**2 for p,y in zip(probabilities,labels)]
print([round(e,6) for e in errors])
print(round(sum(errors)/len(errors),6),"on",len(errors),"labelled cases")
```

Expected output

```text
[0.04, 0.04, 0.16, 0.16]
0.1 on 4 labelled cases
```

**Read the result.** The four squared errors sum to 0.40, so the mean is 0.10 on four labeled cases. A pending case should add neither a zero error nor a case to this denominator.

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

<a id="lesson-28-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 28.1.1 / Steps 6–7 · Model and app · What is the denominator of known outcomes on January 8?</strong></p>

<a id="lesson-28-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

Zero. Before the first release on January 11 the number of known subscriptions divided by the number of known outcomes is 0/0, which is undefined.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Treat the denominator of known outcomes explicitly.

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

<a id="quiz-28-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change the last label to one. Compute the new squared error and mean. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.1.1.md) · [Fresh retry](practice/28.1.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.

<a id="lesson-28-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** As of January 8 none of the first training calls has a released outcome. Treat the denominator of known outcomes explicitly.

**Check your understanding.** What is the denominator of known outcomes on January 8?

**Try it.** A call receives probability 0.2 and later has outcome zero. When may it contribute its Brier error, and how much is it?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-28-1-1)

**You’re ready to continue when you can add a prediction to a performance metric after its outcome arrives** on the closing exercise and explain how you checked your answer.

**Next unit.** [28.1.2 · Data and Prediction Monitoring](02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause). There you will investigate a change in observed inputs before interpreting its cause.

<!-- learning-navigation: start 28.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 3 of 12 in this chapter**
> 📍 Course step 446 of 579 · Current lesson 28.1.1
>
> **[Next → 28.1.2 Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause)**
>
> [← Previous · 28.1 Monitor data,decisions,outcomes and service together](README.md#monitor-datadecisionsoutcomes-and-service-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-1-1)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.1.png)

<!-- learning-navigation: end 28.1.1 bottom -->
