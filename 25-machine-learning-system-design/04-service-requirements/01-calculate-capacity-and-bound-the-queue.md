<!-- node-id: 25.4.1; role: section -->
# Calculate capacity and bound the queue

**By the end of this unit, you can estimate ideal worker capacity and distinguish it from actual throughput.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [25 Machine Learning System Design](../README.md#machine-learning-system-design) → [25.4 Non-Functional Requirements](README.md#specify-reliabilitycost-and-ownership) → 25.4.1 Calculate Capacity, Backpressure and Service Objectives

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [25.4 · Non-Functional Requirements](README.md#specify-reliabilitycost-and-ownership) introduces how to turn a reliability goal into a measurable service condition.

**Before you start.** A system consists of components that exchange data. An interface states what each component accepts and returns. [Revisit 5.1.4 · Constraints and Assumptions](../../05-problem-framing-and-data-collection/01-problem-definition/04-make-constraints-measurable.md#make-constraints-measurable).

<!-- unit-reading-map -->

**In this unit**

[1. Calculate capacity and bound the queue](#lesson-25-4-1-part-1) · [2. Work it out · Estimate ideal worker capacity and distinguish it from actual throughput](#lesson-25-4-1-part-2) · [3. Model and app · What additional measurements are necessary to estimate queue capacity?](#lesson-25-4-1-part-3) · [Practice and answers](#lesson-25-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 25.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 6 of 7 in this chapter**
> 📍 Course step 421 of 579 · Current lesson 25.4.1
>
> **[Next → 25.5 Apply one design method to different use cases](../05-case-studies/README.md#apply-one-design-method-to-different-use-cases)**
>
> [← Previous · 25.4 Specify reliability,cost and ownership](README.md#specify-reliabilitycost-and-ownership)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-4-1)

<!-- learning-navigation: end 25.4.1 top -->

</details>

<a id="lesson-25-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 25.4.1 / Steps 1–3 · Calculate capacity and bound the queue</strong></p>

<a id="lesson-25-4-1-step-1"></a>

## 1. Introduction: build intuition

A worker handling one request at a time takes 0.1 second per request. Can arrivals outrun service?

A batch of four establishes ordering, not service capacity.

<a id="lesson-25-4-1-step-2"></a>

## 2. What it is and why it matters

At40requests/second and.05seconds mean service time,the average in-service concurrency is about2 under stable conditions. A single worker supplies about20requests/second before overhead. Two workers at ideal full utilization leave no headroom for variance,so benchmark the intended workload and choose margin. Queueing time can grow sharply near saturation.

Backpressure can reject,defer or slow work according to the contract. A bounded queue prevents unbounded memory growth,but a rejection needs a recoverable status. Estimate memory from concurrency and model/request size,measure latency quantiles,and record cost per useful result. Recovery-time objective limits restoration delay;recovery-point objective limits data loss. Validate rollback and replay using the local project. Quantiles need a declared convention and realistic load.

**In the shared project.** System design specifies which component owns each step, the data each accepts or returns and the time available. Latency is elapsed time for one request; throughput counts requests completed per time unit.

<a id="lesson-25-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start design with the decision deadline and contract. More components can increase cost or delay without improving the user’s decision.

Bound queues when traffic can arrive faster than workers can finish and measure delays under load.

<a id="lesson-25-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 25.4.1 / Steps 4–5 · Work it out · Estimate ideal worker capacity and distinguish it from actual throughput</strong></p>

<a id="lesson-25-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Repeated inputs make an easy ordering check. The first two calls are phone, the next two email.

**Miniature example.**

![Arrivals40/sec. Mean service.05sec. Average concurrency2. Queue2:third task deferred.](../../assets/figures/25-machine-learning-system-design/04-service-requirements/figures/25.4.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-25-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A worker handling one request at a time takes 0.1 second per request. Use this case to estimate ideal worker capacity and distinguish it from actual throughput.

**Worked reasoning.** Its ideal rate is ten per second before queueing, retries or other overhead.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 25.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>qps</code> | <code>40</code> |
| Line 2 · <code>service_seconds</code> | <code>0.05</code> |
| Terminal · final line | <code>worker ideal qps 20.0</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.4.1.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/04-service-requirements/examples/25.4.1.py`.

```python
from queue import Queue,Full
qps, service_seconds = 40.,.05
print("mean concurrency",qps*service_seconds)
queue = Queue(maxsize=2)
for task in ["A","B","C"]:
    try:
        queue.put_nowait(task)
        print(task,"queued")
    except Full:
        print(task,"defer with retry status")
print("worker ideal qps",1/service_seconds)
```

Expected output

```text
mean concurrency 2.0
A queued
B queued
C defer with retry status
worker ideal qps 20.0
```

**Read the result.** A and B enter the bounded queue. C receives a defer response. The ideal worker rate of twenty jobs per second does not create an extra queue slot during a burst.

<details markdown="1"><summary>Shared project comparison · batch</summary>

**Hand check on the call records.** Score the four inputs in order. Then form two chunks of two, score each and concatenate their results in the original order. Both runs yield approximately 0.294899, 0.294899, 0.330067 and 0.330067.

From the course folder run `python projects/pre-call/course_cases.py batch`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (batch)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_ordered_outputs` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    batch = run(["batch"])["batch"]
    print(batch["records"], batch["batches"], batch["same_ordered_outputs"])
    print(batch["probabilities"])

</details>

<a id="lesson-25-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 25.4.1 / Steps 6–7 · Model and app · What additional measurements are necessary to estimate queue capacity?</strong></p>

<a id="lesson-25-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

Measure arrivals per unit time, the time a worker takes per request, available workers and the response deadline. Four correctly ordered outputs alone give no arrival rate or queue capacity.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-25-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Estimating queue size requires arrival rate, processing time and a deadline.

The form exposes a single-request endpoint. The offline chunk experiment passes each request through the same scorer and keeps its result in event order.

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

<a id="quiz-25-4-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use queue capacity1. Which tasks defer? Explain why retries need stable identities. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.4.1.md) · [Fresh retry](practice/25.4.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-25-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A batch of four establishes ordering, not service capacity. Estimating queue size requires arrival rate, processing time and a deadline.

**Check your understanding.** What additional measurements are necessary to estimate queue capacity?

**Try it.** A worker takes 50 milliseconds per request with one request at a time. What is its ideal capacity before overhead?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-25-4-1)

**You’re ready to continue when you can estimate ideal worker capacity and distinguish it from actual throughput** on the closing exercise and explain how you checked your answer.

**Next unit.** [25.5 · Classic System Design Case Studies](../05-case-studies/README.md#apply-one-design-method-to-different-use-cases). There you will adapt an application contract when the decision changes.

<!-- learning-navigation: start 25.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 6 of 7 in this chapter**
> 📍 Course step 421 of 579 · Current lesson 25.4.1
>
> **[Next → 25.5 Apply one design method to different use cases](../05-case-studies/README.md#apply-one-design-method-to-different-use-cases)**
>
> [← Previous · 25.4 Specify reliability,cost and ownership](README.md#specify-reliabilitycost-and-ownership)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-4-1)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/04-service-requirements/figures/25.4.1.png)

<!-- learning-navigation: end 25.4.1 bottom -->
