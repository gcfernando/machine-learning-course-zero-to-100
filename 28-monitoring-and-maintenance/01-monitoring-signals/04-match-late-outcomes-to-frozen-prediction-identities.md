<!-- node-id: 28.1.4; role: section -->
# Match late outcomes to frozen prediction identities

**By the end of this unit, you can match a delayed label to the original scoring opportunity.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [28 Monitoring and Maintenance](../README.md#monitoring-and-maintenance) → [28.1 What to Monitor](README.md#monitor-datadecisionsoutcomes-and-service-together) → 28.1.4 Match Batch Predictions to Later Outcomes

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [28.1 · What to Monitor](README.md#monitor-datadecisionsoutcomes-and-service-together) introduces how to report how many predictions are actually covered by an outcome metric.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Match late outcomes to frozen prediction identities](#lesson-28-1-4-part-1) · [2. Work it out · Match a delayed label to the original scoring opportunity](#lesson-28-1-4-part-2) · [3. Model and app · Why can a customer-only join attach the wrong label?](#lesson-28-1-4-part-3) · [Practice and answers](#lesson-28-1-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 6 of 12 in this chapter**
> 📍 Course step 449 of 579 · Current lesson 28.1.4
>
> **[Next → 28.2 Choose a drift comparison with assumptions](../02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions)**
>
> [← Previous · 28.1.3 Monitor request reliability and resource use](03-monitor-request-reliability-and-resource-use.md#monitor-request-reliability-and-resource-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-1-4)

<!-- learning-navigation: end 28.1.4 top -->

</details>

<a id="lesson-28-1-4-part-1"></a>

<p class="lesson-band"><strong>Section 28.1.4 / Steps 1–3 · Match late outcomes to frozen prediction identities</strong></p>

<a id="lesson-28-1-4-step-1"></a>

## 1. Introduction: build intuition

Which four of six predictions can be scored today?

Join an outcome by immutable event ID.

<a id="lesson-28-1-4-step-2"></a>

## 2. What it is and why it matters

A ledger stores P0throughP5once. Four labels arrive by reporting day11;P4arrives day12 andP5has not arrived. Match by prediction identity and the declared outcome window. A duplicate label must not double the denominator. An unmatched label needs review and stays outside the score. A revised conflicting label needs an explicit version/adjudication rule.

The code uses a small immutable score map and only accepts a repeated label when payload agrees. At day11,the report is4of6labelled,two pending. At day12,it is5of6,one pending. The operations project additionally tests interrupted batch replay with two rejected inputs;the pre-call monitor evaluates96frozen HTTP outputs under the same principle.

**In the shared project.** Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

<a id="lesson-28-1-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Match late labels to immutable event and model identities before calculating prediction error.

<a id="lesson-28-1-4-part-2"></a>

<p class="lesson-band"><strong>Section 28.1.4 / Steps 4–5 · Work it out · Match a delayed label to the original scoring opportunity</strong></p>

<a id="lesson-28-1-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Searching for a customer gives two matching events. A particular event has one call ID.

**Miniature example.**

![PredictionsP0–P5. Day11 labelsP0–P3. DuplicateP0 counted once. Day12 P4arrives;P5pending.](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-28-1-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A customer has two calls. Use this case to match a delayed label to the original scoring opportunity.

**Worked reasoning.** Joining only by customer could attach one label to both scores. Use the event-level identifier and check uniqueness.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 28.1.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>ledger</code> | <code>{&#x27;P0&#x27;: 0.5, &#x27;P1&#x27;: 0.5, &#x27;P2&#x27;: 0.5, &#x27;P3&#x27;: 0.5, &#x27;P4&#x27;: 0.5, &#x27;P5&#x27;: 0.5}</code> |
| Terminal · final line | <code>12 5 1 [&#x27;unknown&#x27;]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.1.4.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/01-monitoring-signals/examples/28.1.4.py`.

```python
ledger = {f"P{i}":.5 for i in range(6)}
arrivals = [("P0",1,10),("P1",0,10),("P2",1,11),("P3",0,11),("P4",1,12),("P0",1,10),("unknown",0,10)]
for cutoff in [11,12]:
    seen = {}
    unmatched = []
    for key,label,day in arrivals:
        if day<=cutoff:
            if key not in ledger:
                unmatched.append(key)
                continue
            if key in seen:
                assert seen[key]==label
            seen[key]=label
    print(cutoff,len(seen),len(ledger)-len(seen),unmatched)
```

Expected output

```text
11 4 2 ['unknown']
12 5 1 ['unknown']
```

**Read the result.** On day 11 four predictions have matched outcomes and two remain pending. A fifth match arrives by day 12. An unknown ID needs investigation before it can affect the reported score.

<details markdown="1"><summary>Shared project comparison · retrieval</summary>

**Hand check on the call records.** Build a lookup with call_id as its key. Looking up call-0-01-0 returns email. Looking up the customer's ID in a customer-to-events index yields both event IDs. An invented missing ID matches zero records.

From the course folder run `python projects/pre-call/course_cases.py retrieval`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (retrieval)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    by_event = {r["call_id"]: r for r in train}
    row = by_event["call-0-01-0"]
    print(row["channel"], [r["call_id"] for r in train if r["customer_id"] == row["customer_id"]])

</details>

<a id="lesson-28-1-4-part-3"></a>

<p class="lesson-band"><strong>Section 28.1.4 / Steps 6–7 · Model and app · Why can a customer-only join attach the wrong label?</strong></p>

<a id="lesson-28-1-4-step-6"></a>

## 6. Show how to apply the concept to a model

Join an outcome by immutable event ID. Joining only on customer can attach the second call's answer to the first prediction.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-1-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Joining only on customer can attach the second call's answer to the first prediction.

The form estimates a new event using two features. A historical lookup would require the event ID; identical features can refer to several events.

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

<a id="quiz-28-1-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Move P4arrival to day13. Report coverage on days11and12. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.1.4.md) · [Fresh retry](practice/28.1.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.

<a id="lesson-28-1-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Join an outcome by immutable event ID. Joining only on customer can attach the second call's answer to the first prediction.

**Check your understanding.** Why can a customer-only join attach the wrong label?

**Try it.** A label arrives for the second opportunity of a customer with two predictions. Which identifier should match it?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-28-1-4)

**You’re ready to continue when you can match a delayed label to the original scoring opportunity** on the closing exercise and explain how you checked your answer.

**Next unit.** [28.2 · Drift Detection Methods](../02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions). There you will design comparable windows for an input-drift check.

<!-- learning-navigation: start 28.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 6 of 12 in this chapter**
> 📍 Course step 449 of 579 · Current lesson 28.1.4
>
> **[Next → 28.2 Choose a drift comparison with assumptions](../02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions)**
>
> [← Previous · 28.1.3 Monitor request reliability and resource use](03-monitor-request-reliability-and-resource-use.md#monitor-request-reliability-and-resource-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-1-4)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.4.png)

<!-- learning-navigation: end 28.1.4 bottom -->
