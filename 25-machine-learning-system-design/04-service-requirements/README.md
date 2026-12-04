<!-- node-id: 25.4; role: topic -->
# Specify reliability,cost and ownership

**By the end of this unit, you can turn a reliability goal into a measurable service condition.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [25 Machine Learning System Design](../README.md#machine-learning-system-design) → 25.4 Non-Functional Requirements

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 25.4.1 | Section | [Calculate capacity and bound the queue](01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [25 · Machine Learning System Design](../README.md#machine-learning-system-design) introduces how to trace a decision deadline through the pieces of a prediction service.

**Before you start.** A system consists of components that exchange data. An interface states what each component accepts and returns. [Revisit 5.1.4 · Constraints and Assumptions](../../05-problem-framing-and-data-collection/01-problem-definition/04-make-constraints-measurable.md#make-constraints-measurable).

<!-- unit-reading-map -->

**In this unit**

[1. Specify reliability,cost and ownership](#lesson-25-4-part-1) · [2. Work it out · Turn a reliability goal into a measurable service condition](#lesson-25-4-part-2) · [3. Model and app · How can the client keep a previous prediction from looking like a fresh success?](#lesson-25-4-part-3) · [Practice and answers](#lesson-25-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 25.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 5 of 7 in this chapter**
> 📍 Course step 420 of 579 · Current lesson 25.4
>
> **[Next → 25.4.1 Calculate capacity and bound the queue](01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue)**
>
> [← Previous · 25.3 Keep online and historical features consistent](../03-data-infrastructure/README.md#keep-online-and-historical-features-consistent)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-4)

<!-- learning-navigation: end 25.4 top -->

</details>

<a id="lesson-25-4-part-1"></a>

<p class="lesson-band"><strong>Topic 25.4 / Steps 1–3 · Specify reliability,cost and ownership</strong></p>

<a id="lesson-25-4-step-1"></a>

## 1. Introduction: build intuition

For a target fraction of successful requests, define success, eligible requests and the measurement window. What does healthy mean to a caller?

Specify how a caller recognizes failure as well as success.

<a id="lesson-25-4-step-2"></a>

## 2. What it is and why it matters

Define a service-level indicator such as the fraction of valid requests answered within100ms and an objective over a stated window. Latency,throughput,availability and freshness can fail independently. Cost includes training,inference,storage and operations. Privacy,security,interpretability and maintainability also constrain the design.

Hidden feedback loops can change which labels exist. Entangled pipelines can let one feature change alter several models. Assign owners,version contracts and test failure behavior. A small dependency graph and reversible promotion can reduce operational uncertainty. Availability percentages need explicit request denominators and exclusions rather than a single uptime statement.

**In the shared project.** System design specifies which component owns each step, the data each accepts or returns and the time available. Latency is elapsed time for one request; throughput counts requests completed per time unit.

<a id="lesson-25-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start design with the decision deadline and contract. More components can increase cost or delay without improving the user’s decision.

Define reliability and cost over explicit workloads and give each failure path an owner.

<a id="lesson-25-4-part-2"></a>

<p class="lesson-band"><strong>Topic 25.4 / Steps 4–5 · Work it out · Turn a reliability goal into a measurable service condition</strong></p>

<a id="lesson-25-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Valid requests4. Within100ms:3. SLI3/4=.75. Define time window and exclusions.](../../assets/figures/25-machine-learning-system-design/04-service-requirements/figures/25.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-25-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For a target fraction of successful requests, define success, eligible requests and the measurement window. Use this case to turn a reliability goal into a measurable service condition.

**Worked reasoning.** Then a team can count the numerator and denominator consistently.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 25.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>latencies_ms</code> | <code>[30, 40, 50, 150]</code> |
| Line 2 · <code>deadline</code> | <code>100</code> |
| Line 3 · <code>good</code> | <code>3</code> |
| Terminal · final line | <code>budget for99percent 0.04</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.4.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/04-service-requirements/examples/25.4.py`.

```python
latencies_ms = [30,40,50,150]
deadline = 100
good = sum(value<=deadline for value in latencies_ms)
print(good,len(latencies_ms),good/len(latencies_ms))
print("budget for99percent",len(latencies_ms)*.01)
```

Expected output

```text
3 4 0.75
budget for99percent 0.04
```

**Read the result.** Three successes in four requests give observed reliability 0.75. A 99% target allows 0.04 failures per four requests on average over a longer window. A single observed failure already exceeds that allowance for this window.

**Fault tolerance.** After a worker commits two rows and stops, replay using stable event IDs. Verify that both rows still appear once and later rows are processed. A successful retry count alone cannot show whether data were duplicated.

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

<a id="lesson-25-4-part-3"></a>

<p class="lesson-band"><strong>Topic 25.4 / Steps 6–7 · Model and app · How can the client keep a previous prediction from looking like a fresh success?</strong></p>

<a id="lesson-25-4-step-6"></a>

## 6. Show how to apply the concept to a model

Specify how a caller recognizes failure as well as success. The form clears an old score if a fresh estimate cannot be obtained.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-25-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The form clears an old score if a fresh estimate cannot be obtained.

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

<a id="quiz-25-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use deadline50ms. Compute the good-request fraction and explain the inclusive boundary. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.4.md) · [Fresh retry](practice/25.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [25.4.1 Calculate capacity and bound the queue](01-calculate-capacity-and-bound-the-queue.md)

<a id="lesson-25-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Specify how a caller recognizes failure as well as success. The form clears an old score if a fresh estimate cannot be obtained.

**Check your understanding.** How can the client keep a previous prediction from looking like a fresh success?

**Try it.** What must accompany a target of 99% successful responses so the target can be measured and acted on?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-25-4)

**You’re ready to continue when you can turn a reliability goal into a measurable service condition** on the closing exercise and explain how you checked your answer.

**Next unit.** [25.4.1 · Calculate Capacity, Backpressure and Service Objectives](01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue). There you will estimate ideal worker capacity and distinguish it from actual throughput.

<!-- learning-navigation: start 25.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 5 of 7 in this chapter**
> 📍 Course step 420 of 579 · Current lesson 25.4
>
> **[Next → 25.4.1 Calculate capacity and bound the queue](01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue)**
>
> [← Previous · 25.3 Keep online and historical features consistent](../03-data-infrastructure/README.md#keep-online-and-historical-features-consistent)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-4)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/04-service-requirements/figures/25.4.png)

<!-- learning-navigation: end 25.4 bottom -->
