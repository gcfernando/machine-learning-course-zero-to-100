<!-- node-id: 25.2; role: topic -->
# Choose batch,online or streaming by the deadline

**By the end of this unit, you can decide whether a cached prediction is valid for a particular request.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [25 Machine Learning System Design](../README.md#machine-learning-system-design) → 25.2 Architectural Patterns

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [25 · Machine Learning System Design](../README.md#machine-learning-system-design) introduces how to trace a decision deadline through the pieces of a prediction service.

**Before you start.** A system consists of components that exchange data. An interface states what each component accepts and returns. [Revisit 5.1.4 · Constraints and Assumptions](../../05-problem-framing-and-data-collection/01-problem-definition/04-make-constraints-measurable.md#make-constraints-measurable).

<!-- unit-reading-map -->

**In this unit**

[1. Choose batch,online or streaming by the deadline](#lesson-25-2-part-1) · [2. Work it out · Decide whether a cached prediction is valid for a particular request](#lesson-25-2-part-2) · [3. Model and app · Which task benefits from batching and which needs a timely single response?](#lesson-25-2-part-3) · [Practice and answers](#lesson-25-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 25.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 3 of 7 in this chapter**
> 📍 Course step 418 of 579 · Current lesson 25.2
>
> **[Next → 25.3 Keep online and historical features consistent](../03-data-infrastructure/README.md#keep-online-and-historical-features-consistent)**
>
> [← Previous · 25.1 Design the decision and its interfaces](../01-design-process/README.md#design-the-decision-and-its-interfaces)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-2)

<!-- learning-navigation: end 25.2 top -->

</details>

<a id="lesson-25-2-part-1"></a>

<p class="lesson-band"><strong>Topic 25.2 / Steps 1–3 · Choose batch,online or streaming by the deadline</strong></p>

<a id="lesson-25-2-step-1"></a>

## 1. Introduction: build intuition

Two identical feature values can produce different scores under different model versions. When must the feature and result be ready?

Four calls can be scored together offline.

<a id="lesson-25-2-step-2"></a>

## 2. What it is and why it matters

Batch scoring processes a scheduled collection. Online scoring answers a request before a deadline. Streaming consumes an ongoing event log and maintains timely state. A recommendation system may retrieve candidates,rank them,then re-rank for policy constraints. Each stage trades recall,latency,cost and freshness.

Batch features can be stale for a fast-changing signal;on-demand computation can increase request latency. Lambda architectures combine batch and speed paths,creating reconciliation work. Kappa architectures emphasize a replayable stream path. Human review and a rule fallback need explicit capacity,queue and pending-state semantics. A cache must include feature/model versions and expire according to a declared freshness rule.

**In the shared project.** System design specifies which component owns each step, the data each accepts or returns and the time available. Latency is elapsed time for one request; throughput counts requests completed per time unit.

<a id="lesson-25-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start design with the decision deadline and contract. More components can increase cost or delay without improving the user’s decision.

Choose batch, request-time or streaming computation according to freshness and response deadlines.

<a id="lesson-25-2-part-2"></a>

<p class="lesson-band"><strong>Topic 25.2 / Steps 4–5 · Work it out · Decide whether a cached prediction is valid for a particular request</strong></p>

<a id="lesson-25-2-step-4"></a>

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

![Cached score.7 at time10. Now12;TTL3. Model version matchesv1. Age2:cache usable.](../../assets/figures/25-machine-learning-system-design/02-patterns/figures/25.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-25-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two identical feature values can produce different scores under different model versions. Use this case to decide whether a cached prediction is valid for a particular request.

**Worked reasoning.** Include the relevant version and policy in the cache identity or invalidate stale entries.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 25.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>cache</code> | <code>{&#x27;value&#x27;: 0.7, &#x27;created&#x27;: 10, &#x27;model&#x27;: &#x27;v1&#x27;}</code> |
| Line 2 · <code>now</code> | <code>12</code> |
| Line 3 · <code>usable</code> | <code>True</code> |
| Terminal · final line | <code>route cache</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.2.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/02-patterns/examples/25.2.py`.

```python
cache = {"value":.7,"created":10,"model":"v1"}
now, ttl, active_model = 12,3,"v1"
usable = now-cache["created"]<=ttl and cache["model"]==active_model
print(usable)
print("route", "cache" if usable else "fresh prediction")
```

Expected output

```text
True
route cache
```

**Read the result.** The cached result is two time units old, within its lifetime of three, and its model version matches. Both tests must pass before the route can return the cached estimate.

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

<a id="lesson-25-2-part-3"></a>

<p class="lesson-band"><strong>Topic 25.2 / Steps 6–7 · Model and app · Which task benefits from batching and which needs a timely single response?</strong></p>

<a id="lesson-25-2-step-6"></a>

## 6. Show how to apply the concept to a model

Four calls can be scored together offline. An individual user needs a response before making the current contact decision.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-25-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

An individual user needs a response before making the current contact decision.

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

<a id="quiz-25-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Set now to14. Which route runs and why? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.2.md) · [Fresh retry](practice/25.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-25-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Four calls can be scored together offline. An individual user needs a response before making the current contact decision.

**Check your understanding.** Which task benefits from batching and which needs a timely single response?

**Try it.** An otherwise fresh cached score was generated by a retired model version. Can it serve a request requiring the current version?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-25-2)

**You’re ready to continue when you can decide whether a cached prediction is valid for a particular request** on the closing exercise and explain how you checked your answer.

**Next unit.** [25.3 · Data Infrastructure](../03-data-infrastructure/README.md#keep-online-and-historical-features-consistent). There you will compute a feature using both event and availability times.

<!-- learning-navigation: start 25.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 3 of 7 in this chapter**
> 📍 Course step 418 of 579 · Current lesson 25.2
>
> **[Next → 25.3 Keep online and historical features consistent](../03-data-infrastructure/README.md#keep-online-and-historical-features-consistent)**
>
> [← Previous · 25.1 Design the decision and its interfaces](../01-design-process/README.md#design-the-decision-and-its-interfaces)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-2)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/02-patterns/figures/25.2.png)

<!-- learning-navigation: end 25.2 bottom -->
