<!-- node-id: 25.3; role: topic -->
# Keep online and historical features consistent

**By the end of this unit, you can compute a feature using both event and availability times.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [25 Machine Learning System Design](../README.md#machine-learning-system-design) → 25.3 Data Infrastructure

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [25 · Machine Learning System Design](../README.md#machine-learning-system-design) introduces how to trace a decision deadline through the pieces of a prediction service.

**Before you start.** A system consists of components that exchange data. An interface states what each component accepts and returns. [Revisit 5.1.4 · Constraints and Assumptions](../../05-problem-framing-and-data-collection/01-problem-definition/04-make-constraints-measurable.md#make-constraints-measurable).

<!-- unit-reading-map -->

**In this unit**

[1. Keep online and historical features consistent](#lesson-25-3-part-1) · [2. Work it out · Compute a feature using both event and availability times](#lesson-25-3-part-2) · [3. Model and app · Which saved feature values must match offline and online?](#lesson-25-3-part-3) · [Practice and answers](#lesson-25-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 25.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 4 of 7 in this chapter**
> 📍 Course step 419 of 579 · Current lesson 25.3
>
> **[Next → 25.4 Specify reliability,cost and ownership](../04-service-requirements/README.md#specify-reliabilitycost-and-ownership)**
>
> [← Previous · 25.2 Choose batch,online or streaming by the deadline](../02-patterns/README.md#choose-batchonline-or-streaming-by-the-deadline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-3)

<!-- learning-navigation: end 25.3 top -->

</details>

<a id="lesson-25-3-part-1"></a>

<p class="lesson-band"><strong>Topic 25.3 / Steps 1–3 · Keep online and historical features consistent</strong></p>

<a id="lesson-25-3-step-1"></a>

## 1. Introduction: build intuition

An event happens at hour two but is first visible at hour five. Which feature value did training use at a historical cutoff?

The training table and online request must map to the same scaled count and ordered indicators.

<a id="lesson-25-3-step-2"></a>

## 2. What it is and why it matters

An offline store supports point-in-time reconstruction. An online store serves recent values quickly. A feature store helps manage definitions and retrieval,but the project still owns arrival-time semantics,late events,units and entity contracts. Warehouses support analytics;lakes retain varied raw objects;lakehouses add managed table structures such as Delta Lake or Iceberg.

ETL transforms before loading;ELT loads before downstream transformation. Spark can process batches,while Kafka/Flink-style systems support logs and stream processing. Embedding stores index vectors with metadata and access rules. Preserve lineage from raw data to feature definition and artifact version. A historical value unavailable by arrival time must remain excluded even if its event time is earlier.

**In the shared project.** System design specifies which component owns each step, the data each accepts or returns and the time available. Latency is elapsed time for one request; throughput counts requests completed per time unit.

<a id="lesson-25-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start design with the decision deadline and contract. More components can increase cost or delay without improving the user’s decision.

Match historical feature construction to online availability whenever late arrivals or corrections are possible.

<a id="lesson-25-3-part-2"></a>

<p class="lesson-band"><strong>Topic 25.3 / Steps 4–5 · Work it out · Compute a feature using both event and availability times</strong></p>

<a id="lesson-25-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Feature event8,arrival9,value2. Feature event9,arrival12,value5. Cutoff10 excludes late arrival. Historical feature2.](../../assets/figures/25-machine-learning-system-design/03-data-infrastructure/figures/25.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-25-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An event happens at hour two but is first visible at hour five. Use this case to compute a feature using both event and availability times.

**Worked reasoning.** A replay at hour three must leave it out, even though its event timestamp is earlier.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 25.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>cutoff</code> | <code>10</code> |
| Line 2 · <code>records</code> | <code>[{&#x27;event&#x27;: 8, &#x27;arrival&#x27;: 9, &#x27;value&#x27;: 2}, {&#x27;event&#x27;: 9, &#x27;arrival&#x27;: 12, &#x27;value&#x27;: 5}]</code> |
| Line 4 · <code>selected</code> | <code>{&#x27;event&#x27;: 8, &#x27;arrival&#x27;: 9, &#x27;value&#x27;: 2}</code> |
| Terminal · final line | <code>2</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.3.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/03-data-infrastructure/examples/25.3.py`.

```python
cutoff = 10
records = [{"event":8,"arrival":9,"value":2}, {"event":9,"arrival":12,"value":5}]
known = [r for r in records if r["event"]<=cutoff and r["arrival"]<=cutoff]
selected = max(known,key=lambda r:r["event"])
print(selected["value"])
```

Expected output

```text
2
```

**Read the result.** At cutoff 10, the event with value 5 has occurred but has yet to arrive. Looking up what the service actually knew returns 2, reproducing the historical decision.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-25-3-part-3"></a>

<p class="lesson-band"><strong>Topic 25.3 / Steps 6–7 · Model and app · Which saved feature values must match offline and online?</strong></p>

<a id="lesson-25-3-step-6"></a>

## 6. Show how to apply the concept to a model

The training table and online request must map to the same scaled count and ordered indicators. Check parity using one named input.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-25-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check parity using one named input.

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

<a id="quiz-25-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use cutoff12. Which value is eligible and selected? Explain the sort. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.3.md) · [Fresh retry](practice/25.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-25-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The training table and online request must map to the same scaled count and ordered indicators. Check parity using one named input.

**Check your understanding.** Which saved feature values must match offline and online?

**Try it.** A source event occurs at time 9 but arrives at time 12. Should a feature computed at time 10 include it?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-25-3)

**You’re ready to continue when you can compute a feature using both event and availability times** on the closing exercise and explain how you checked your answer.

**Next unit.** [25.4 · Non-Functional Requirements](../04-service-requirements/README.md#specify-reliabilitycost-and-ownership). There you will turn a reliability goal into a measurable service condition.

<!-- learning-navigation: start 25.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 4 of 7 in this chapter**
> 📍 Course step 419 of 579 · Current lesson 25.3
>
> **[Next → 25.4 Specify reliability,cost and ownership](../04-service-requirements/README.md#specify-reliabilitycost-and-ownership)**
>
> [← Previous · 25.2 Choose batch,online or streaming by the deadline](../02-patterns/README.md#choose-batchonline-or-streaming-by-the-deadline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-3)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/03-data-infrastructure/figures/25.3.png)

<!-- learning-navigation: end 25.3 bottom -->
