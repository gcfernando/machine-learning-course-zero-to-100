<!-- node-id: 25.1; role: topic -->
# Design the decision and its interfaces

**By the end of this unit, you can specify who owns the score, action and response fields in a design.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [25 Machine Learning System Design](../README.md#machine-learning-system-design) → 25.1 System Design Process

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [25 · Machine Learning System Design](../README.md#machine-learning-system-design) introduces how to trace a decision deadline through the pieces of a prediction service.

**Before you start.** A system consists of components that exchange data. An interface states what each component accepts and returns. [Revisit 5.1.4 · Constraints and Assumptions](../../05-problem-framing-and-data-collection/01-problem-definition/04-make-constraints-measurable.md#make-constraints-measurable).

<!-- unit-reading-map -->

**In this unit**

[1. Design the decision and its interfaces](#lesson-25-1-part-1) · [2. Work it out · Specify who owns the score, action and response fields in a design](#lesson-25-1-part-2) · [3. Model and app · What should the client and the backend agree on before fitting?](#lesson-25-1-part-3) · [Practice and answers](#lesson-25-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 25.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 2 of 7 in this chapter**
> 📍 Course step 417 of 579 · Current lesson 25.1
>
> **[Next → 25.2 Choose batch,online or streaming by the deadline](../02-patterns/README.md#choose-batchonline-or-streaming-by-the-deadline)**
>
> [← Previous · 25 Machine learning system design](../README.md#machine-learning-system-design)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-1)

<!-- learning-navigation: end 25.1 top -->

</details>

<a id="lesson-25-1-part-1"></a>

<p class="lesson-band"><strong>Topic 25.1 / Steps 1–3 · Design the decision and its interfaces</strong></p>

<a id="lesson-25-1-step-1"></a>

## 1. Introduction: build intuition

Draw separate boxes for estimating a chance and applying a cutoff. Where does the prediction change an action?

Freeze names, types and units on both sides.

<a id="lesson-25-1-step-2"></a>

## 2. What it is and why it matters

For our delivery service,an order arrives,validated features enter the model,and an action policy chooses inspection or normal processing. State users,scale,deadline,feature freshness,label delay and operating budget before choosing infrastructure. Preserve the current rule baseline and measure both offline prediction and online decision outcomes.

Draw ingestion,feature computation,fitting,registry,serving,monitoring and feedback ownership. Each arrow needs a schema,identity and failure response. A service can remain healthy while its labels silently stop arriving. A system design therefore includes who notices missing evidence and who can restore a version. The local pre-call service and operations ledger provide runnable instances of these boundaries.

**In the shared project.** System design specifies which component owns each step, the data each accepts or returns and the time available. Latency is elapsed time for one request; throughput counts requests completed per time unit.

<a id="lesson-25-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start design with the decision deadline and contract. More components can increase cost or delay without improving the user’s decision.

Define raw request, prediction and policy interfaces so each stage can be tested independently.

<a id="lesson-25-1-part-2"></a>

<p class="lesson-band"><strong>Topic 25.1 / Steps 4–5 · Work it out · Specify who owns the score, action and response fields in a design</strong></p>

<a id="lesson-25-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Incoming orderA. Validate schema and units. Predict then choose action. Record version and later outcome.](../../assets/figures/25-machine-learning-system-design/01-design-process/figures/25.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-25-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Draw separate boxes for estimating a chance and applying a cutoff. Use this case to specify who owns the score, action and response fields in a design.

**Worked reasoning.** An API can return both results so a caller can distinguish a model change from a policy change.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 25.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>stages</code> | <code>[&#x27;validate&#x27;, &#x27;features&#x27;, &#x27;predict&#x27;, &#x27;policy&#x27;, &#x27;record&#x27;]</code> |
| Line 2 · <code>request</code> | <code>{&#x27;order_id&#x27;: &#x27;A&#x27;, &#x27;items&#x27;: 4}</code> |
| Terminal · final line | <code>A record</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.1.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/01-design-process/examples/25.1.py`.

```python
stages = ["validate","features","predict","policy","record"]
request = {"order_id":"A","items":4}
assert isinstance(request["items"],int) and request["items"]>=0
for stage in stages:
    print(request["order_id"],stage)
```

Expected output

```text
A validate
A features
A predict
A policy
A record
```

**Read the result.** The identifier A survives validation, feature preparation, prediction, policy and recording. Keeping the identifier lets you trace one decision even when different components handle it.

**Build-versus-buy decisions.** Compare a fixed in-house cost of 100 units plus one per request with a vendor price of three per request. At 50 requests the costs tie. Accuracy, data handling, support and switching costs also affect the decision.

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

<a id="lesson-25-1-part-3"></a>

<p class="lesson-band"><strong>Topic 25.1 / Steps 6–7 · Model and app · What should the client and the backend agree on before fitting?</strong></p>

<a id="lesson-25-1-step-6"></a>

## 6. Show how to apply the concept to a model

Freeze names, types and units on both sides. A mismatch can prevent even a well-trained model from producing a useful estimate.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-25-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A mismatch can prevent even a well-trained model from producing a useful estimate.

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

<a id="quiz-25-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change items to minus one. Which stage should stop the request,and what should happen to the remaining stages? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.1.md) · [Fresh retry](practice/25.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-25-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Freeze names, types and units on both sides. A mismatch can prevent even a well-trained model from producing a useful estimate.

**Check your understanding.** What should the client and the backend agree on before fitting?

**Try it.** Where should the contract distinguish a subscription chance from the action taken on that chance?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-25-1)

**You’re ready to continue when you can specify who owns the score, action and response fields in a design** on the closing exercise and explain how you checked your answer.

**Next unit.** [25.2 · Architectural Patterns](../02-patterns/README.md#choose-batchonline-or-streaming-by-the-deadline). There you will decide whether a cached prediction is valid for a particular request.

<!-- learning-navigation: start 25.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 2 of 7 in this chapter**
> 📍 Course step 417 of 579 · Current lesson 25.1
>
> **[Next → 25.2 Choose batch,online or streaming by the deadline](../02-patterns/README.md#choose-batchonline-or-streaming-by-the-deadline)**
>
> [← Previous · 25 Machine learning system design](../README.md#machine-learning-system-design)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-1)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/01-design-process/figures/25.1.png)

<!-- learning-navigation: end 25.1 bottom -->
