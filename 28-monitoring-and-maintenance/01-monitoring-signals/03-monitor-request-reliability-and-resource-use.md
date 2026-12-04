<!-- node-id: 28.1.3; role: section -->
# Monitor request reliability and resource use

**By the end of this unit, you can calculate request throughput and success rate with explicit denominators.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [28 Monitoring and Maintenance](../README.md#monitoring-and-maintenance) → [28.1 What to Monitor](README.md#monitor-datadecisionsoutcomes-and-service-together) → 28.1.3 Operational Monitoring

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [28.1 · What to Monitor](README.md#monitor-datadecisionsoutcomes-and-service-together) introduces how to report how many predictions are actually covered by an outcome metric.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Monitor request reliability and resource use](#lesson-28-1-3-part-1) · [2. Work it out · Calculate request throughput and success rate with explicit denominators](#lesson-28-1-3-part-2) · [3. Model and app · How do invalid-request counts differ from prediction-error counts?](#lesson-28-1-3-part-3) · [Practice and answers](#lesson-28-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 5 of 12 in this chapter**
> 📍 Course step 448 of 579 · Current lesson 28.1.3
>
> **[Next → 28.1.4 Match late outcomes to frozen prediction identities](04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities)**
>
> [← Previous · 28.1.2 Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-1-3)

<!-- learning-navigation: end 28.1.3 top -->

</details>

<a id="lesson-28-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 28.1.3 / Steps 1–3 · Monitor request reliability and resource use</strong></p>

<a id="lesson-28-1-3-step-1"></a>

## 1. Introduction: build intuition

Twenty requests arrive in four seconds and eighteen succeed. Are callers getting usable results on time?

Count invalid requests and server failures separately from wrong predictions.

<a id="lesson-28-1-3-step-2"></a>

## 2. What it is and why it matters

Track request counts,validity errors,latency quantiles,throughput,resource use and cost with a model/version label. Define which requests count in the service objective. A validation rejection can be correct behavior even though a caller needs recovery guidance.

CPU,GPU and memory measurements need a sampling interval and scope. Quantile aggregation across replicas requires an appropriate histogram or raw distribution;averaging per-replica p95values does not generally yield a global p95. Compare rates over windows and include low-volume uncertainty. The example counts deadline compliance under an inclusive100ms rule.

**In the shared project.** Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

<a id="lesson-28-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Measure throughput, success and tail latency under the same declared time window and workload.

<a id="lesson-28-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 28.1.3 / Steps 4–5 · Work it out · Calculate request throughput and success rate with explicit denominators</strong></p>

<a id="lesson-28-1-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Four valid requests. Three within100ms. One deadline miss. Two-second throughput2/sec.](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-28-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Twenty requests arrive in four seconds and eighteen succeed. Use this case to calculate request throughput and success rate with explicit denominators.

**Worked reasoning.** Arrival throughput is five per second. The observed success fraction is eighteen twentieths.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 28.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>latencies</code> | <code>[20, 30, 50, 150]</code> |
| Line 2 · <code>deadline</code> | <code>100</code> |
| Terminal · final line | <code>throughput 2.0 requests per second over2seconds</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.1.3.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/01-monitoring-signals/examples/28.1.3.py`.

```python
latencies = [20,30,50,150]
deadline = 100
print(sum(t<=deadline for t in latencies),len(latencies))
print("throughput",len(latencies)/2,"requests per second over2seconds")
```

Expected output

```text
3 4
throughput 2.0 requests per second over2seconds
```

**Read the result.** Four requests in two seconds give two requests per second, including the failed request. Three successes in four attempts answer the separate reliability question.

<details markdown="1"><summary>Shared project comparison · schema</summary>

**Hand check on the call records.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

</details>

<a id="lesson-28-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 28.1.3 / Steps 6–7 · Model and app · How do invalid-request counts differ from prediction-error counts?</strong></p>

<a id="lesson-28-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

Count invalid requests and server failures separately from wrong predictions. They involve different populations and remedies.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

They involve different populations and remedies.

First submit the valid request. A negative count is stopped by the form; sending it directly to the API produces a validation error before scoring.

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

<a id="quiz-28-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use deadline50. Report timely count and explain the boundary. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.1.3.md) · [Fresh retry](practice/28.1.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.

<a id="lesson-28-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Count invalid requests and server failures separately from wrong predictions. They involve different populations and remedies.

**Check your understanding.** How do invalid-request counts differ from prediction-error counts?

**Try it.** A service receives ten requests in two seconds and returns nine valid predictions. Find throughput and observed success rate.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-28-1-3)

**You’re ready to continue when you can calculate request throughput and success rate with explicit denominators** on the closing exercise and explain how you checked your answer.

**Next unit.** [28.1.4 · Match Batch Predictions to Later Outcomes](04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities). There you will match a delayed label to the original scoring opportunity.

<!-- learning-navigation: start 28.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 5 of 12 in this chapter**
> 📍 Course step 448 of 579 · Current lesson 28.1.3
>
> **[Next → 28.1.4 Match late outcomes to frozen prediction identities](04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities)**
>
> [← Previous · 28.1.2 Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-1-3)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.3.png)

<!-- learning-navigation: end 28.1.3 bottom -->
