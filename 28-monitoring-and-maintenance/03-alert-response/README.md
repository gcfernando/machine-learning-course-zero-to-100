<!-- node-id: 28.3; role: topic -->
# Tie alerts to an owner and a response

**By the end of this unit, you can choose a first investigation for a monitoring alert.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [28 Monitoring and Maintenance](../README.md#monitoring-and-maintenance) → 28.3 Alerting and Response

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 28.3.1 | Section | [Triage a changed cohort while labels mature](01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [28 · Monitoring and Maintenance](../README.md#monitoring-and-maintenance) introduces how to separate immediately observable service signals from outcomes that arrive later.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Tie alerts to an owner and a response](#lesson-28-3-part-1) · [2. Work it out · Choose a first investigation for a monitoring alert](#lesson-28-3-part-2) · [3. Model and app · Who should act on an alert and when is its evidence mature enough?](#lesson-28-3-part-3) · [Practice and answers](#lesson-28-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 8 of 12 in this chapter**
> 📍 Course step 451 of 579 · Current lesson 28.3
>
> **[Next → 28.3.1 Triage a changed cohort while labels mature](01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature)**
>
> [← Previous · 28.2 Choose a drift comparison with assumptions](../02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-3)

<!-- learning-navigation: end 28.3 top -->

</details>

<a id="lesson-28-3-part-1"></a>

<p class="lesson-band"><strong>Topic 28.3 / Steps 1–3 · Tie alerts to an owner and a response</strong></p>

<a id="lesson-28-3-step-1"></a>

## 1. Introduction: build intuition

What will happen when an alert fires?

An alert needs an owner and a decision.

<a id="lesson-28-3-step-2"></a>

## 2. What it is and why it matters

State the condition,window,severity,owner and first diagnostic query. A schema error can warrant immediate input rejection. A sustained drift distance can warrant investigation while labels mature. A confirmed safety or error regression can warrant fallback or rollback under a declared policy.

Separate data-pipeline failures from changed world conditions. Inspect units,versions,label latency,segments and recent releases before deciding to retrain. Avoid alert storms by grouping symptoms and defining persistence or suppression rules. A runbook needs a reversible action and a recovery check,not just a notification. The local service exercises artifact rejection and approved rollback.

**In the shared project.** Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

<a id="lesson-28-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Attach an alert to an owner, evidence-gathering action and reassessment time.

<a id="lesson-28-3-part-2"></a>

<p class="lesson-band"><strong>Topic 28.3 / Steps 4–5 · Work it out · Choose a first investigation for a monitoring alert</strong></p>

<a id="lesson-28-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![Schema valid. Drift alert present. No confirmed harm yet. Investigate before retraining.](../../assets/figures/28-monitoring-and-maintenance/03-alert-response/figures/28.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-28-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** When unfamiliar channels increase, inspect a few raw events and the importer version. Use this case to choose a first investigation for a monitoring alert.

**Worked reasoning.** This can distinguish a source spelling change from a change in users.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 28.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>incident</code> | <code>{&#x27;schema_ok&#x27;: True, &#x27;drift_alert&#x27;: True, &#x27;confirmed_harm&#x27;: False}</code> |
| Terminal · final line | <code>investigate; await valid outcome evidence</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.3.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/03-alert-response/examples/28.3.py`.

```python
incident = {"schema_ok":True,"drift_alert":True,"confirmed_harm":False}
if not incident["schema_ok"]:
    action = "reject inputs and investigate pipeline"
elif incident["confirmed_harm"]:
    action = "activate approved fallback and review rollback"
elif incident["drift_alert"]:
    action = "investigate; await valid outcome evidence"
else:
    action = "continue monitoring"
print(action)
```

Expected output

```text
investigate; await valid outcome evidence
```

**Read the result.** The alert asks someone to investigate while waiting for valid outcomes. Put a named person and a follow-up check beside an alert so a signal can lead to a decision.

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-28-3-part-3"></a>

<p class="lesson-band"><strong>Topic 28.3 / Steps 6–7 · Model and app · Who should act on an alert and when is its evidence mature enough?</strong></p>

<a id="lesson-28-3-step-6"></a>

## 6. Show how to apply the concept to a model

An alert needs an owner and a decision. Define how many mature outcomes are required before changing a contact policy.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Define how many mature outcomes are required before changing a contact policy.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="quiz-28-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Set confirmed_harmTrue. Which action runs and what evidence should be preserved? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.3.md) · [Fresh retry](practice/28.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [28.3.1 Triage a changed cohort while labels mature](01-triage-a-changed-cohort-while-labels-mature.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.

<a id="lesson-28-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An alert needs an owner and a decision. Define how many mature outcomes are required before changing a contact policy.

**Check your understanding.** Who should act on an alert and when is its evidence mature enough?

**Try it.** An alert detects more unfamiliar channels today. What is a useful first action before changing the model?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-28-3)

**You’re ready to continue when you can choose a first investigation for a monitoring alert** on the closing exercise and explain how you checked your answer.

**Next unit.** [28.3.1 · Triage Drift With Delayed Labels](01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature). There you will report performance with its label maturity and coverage.

<!-- learning-navigation: start 28.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 8 of 12 in this chapter**
> 📍 Course step 451 of 579 · Current lesson 28.3
>
> **[Next → 28.3.1 Triage a changed cohort while labels mature](01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature)**
>
> [← Previous · 28.2 Choose a drift comparison with assumptions](../02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-3)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/03-alert-response/figures/28.3.png)

<!-- learning-navigation: end 28.3 bottom -->
