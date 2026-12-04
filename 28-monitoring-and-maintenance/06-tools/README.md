<!-- node-id: 28.6; role: topic -->
# Choose tools around evidence and ownership

**By the end of this unit, you can choose useful aggregate monitoring labels with bounded numbers of values.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [28 Monitoring and Maintenance](../README.md#monitoring-and-maintenance) → 28.6 Monitoring Tools

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [28 · Monitoring and Maintenance](../README.md#monitoring-and-maintenance) introduces how to separate immediately observable service signals from outcomes that arrive later.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Choose tools around evidence and ownership](#lesson-28-6-part-1) · [2. Work it out · Choose useful aggregate monitoring labels with bounded numbers of values](#lesson-28-6-part-2) · [3. Model and app · Which identities must survive a change of monitoring tool?](#lesson-28-6-part-3) · [Practice and answers](#lesson-28-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 12 of 12 in this chapter**
> 📍 Course step 455 of 579 · Current lesson 28.6
>
> **[Next → 29 Distributed and scalable machine learning](../../29-distributed-and-scalable-machine-learning/README.md#distributed-and-scalable-machine-learning)**
>
> [← Previous · 28.5 Draw a dashboard with honest denominators](../05-visualization/README.md#draw-a-dashboard-with-honest-denominators)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-6)

<!-- learning-navigation: end 28.6 top -->

</details>

<a id="lesson-28-6-part-1"></a>

<p class="lesson-band"><strong>Topic 28.6 / Steps 1–3 · Choose tools around evidence and ownership</strong></p>

<a id="lesson-28-6-step-1"></a>

## 1. Introduction: build intuition

Which monitoring layer owns this signal?

Preserve event identity and serving version throughout the monitoring toolchain so a disputed result can be reproduced.

<a id="lesson-28-6-step-2"></a>

## 2. What it is and why it matters

Infrastructure tools such as Prometheus collect time series,andGrafana visualizes them. ML-oriented platforms such as Evidently,NannyML,whylogs,Arize andFiddler provide different data/performance analysis workflows. Generative-system tracing such as Langfuse,LangSmith andPhoenix adds retrieval,tool andgeneration context. Their features anddeployment options change over time.

Choose based on required signals,labels,privacy,retention,ownership andcost. A tool cannot infer ground truth that was never collected. Keep high-cardinality or sensitive user identifiers out of metric labels;use controlled event logs when case-level analysis is required. The fixture demonstrates bounded version/status dimensions rather than exposing request IDs in a time-series label.

**In the shared project.** Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

<a id="lesson-28-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Select monitoring labels and tools that answer operational questions without exposing unnecessary identities.

<a id="lesson-28-6-part-2"></a>

<p class="lesson-band"><strong>Topic 28.6 / Steps 4–5 · Work it out · Choose useful aggregate monitoring labels with bounded numbers of values</strong></p>

<a id="lesson-28-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Counter prediction_requests_total. Labels modelv1,statusok. Value6. No customer identifier label.](../../assets/figures/28-monitoring-and-maintenance/06-tools/figures/28.6.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-28-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Count requests by model version or response status. Use this case to choose useful aggregate monitoring labels with bounded numbers of values.

**Worked reasoning.** Using a different metric label for every customer creates a separate series per person and makes the aggregate hard to use.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 28.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>metric</code> | <code>{&#x27;name&#x27;: &#x27;prediction_requests_total&#x27;, &#x27;labels&#x27;: {&#x27;model&#x27;: &#x27;v1&#x27;, &#x27;status&#x27;: &#x27;ok&#x27;}, &#x27;value&#x27;: 6}</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.6.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/06-tools/examples/28.6.py`.

```python
metric = {"name":"prediction_requests_total","labels":{"model":"v1","status":"ok"},"value":6}
allowed = {"model","status"}
print(set(metric["labels"])<=allowed)
assert "customer_id" not in metric["labels"]
```

Expected output

```text
True
```

**Read the result.** The example accepts model and status as metric labels. A per-customer label would create a new series for every identity and spread identifiable information through monitoring.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-28-6-part-3"></a>

<p class="lesson-band"><strong>Topic 28.6 / Steps 6–7 · Model and app · Which identities must survive a change of monitoring tool?</strong></p>

<a id="lesson-28-6-step-6"></a>

## 6. Show how to apply the concept to a model

Preserve event identity and serving version throughout the monitoring toolchain so a disputed result can be reproduced.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Preserve event identity and serving version throughout the monitoring toolchain so a disputed result can be reproduced.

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

<a id="quiz-28-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Add customer_id as a metric label. Which check rejects it andwhy? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.6.md) · [Fresh retry](practice/28.6.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-28-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Preserve event identity and serving version throughout the monitoring toolchain so a disputed result can be reproduced.

**Check your understanding.** Which identities must survive a change of monitoring tool?

**Try it.** Would customer_id be a good label for a general request-count metric? What would you use instead?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-28-6)

**You’re ready to continue when you can choose useful aggregate monitoring labels with bounded numbers of values** on the closing exercise and explain how you checked your answer.

**Next unit.** [29 · Distributed and Scalable Machine Learning](../../29-distributed-and-scalable-machine-learning/README.md#distributed-and-scalable-machine-learning). There you will preserve event identity when recombining distributed predictions.

<!-- learning-navigation: start 28.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 12 of 12 in this chapter**
> 📍 Course step 455 of 579 · Current lesson 28.6
>
> **[Next → 29 Distributed and scalable machine learning](../../29-distributed-and-scalable-machine-learning/README.md#distributed-and-scalable-machine-learning)**
>
> [← Previous · 28.5 Draw a dashboard with honest denominators](../05-visualization/README.md#draw-a-dashboard-with-honest-denominators)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-6)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/06-tools/figures/28.6.png)

<!-- learning-navigation: end 28.6 bottom -->
