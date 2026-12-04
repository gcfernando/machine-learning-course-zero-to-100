<!-- node-id: 27.1.1; role: section -->
# Reconcile a Batch Run and a Safe Retry

**By the end of this unit, you can reconcile batch outputs after retrying a previously processed input.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [27 Model Deployment and Serving](../README.md#model-deployment-and-serving) → [27.1 Deployment Patterns](README.md#deployment-patterns) → 27.1.1 Reconcile a Batch Run and a Safe Retry

**Build on the parent lesson.** [27.1 · Deployment Patterns](README.md#deployment-patterns) introduces how to choose between scheduled batch scores and a request-time prediction.

**Before you start.** A client sends a request to a service. The service validates it, prepares the inputs, scores a saved model and returns a response. [Revisit 25.1 · System Design Process](../../25-machine-learning-system-design/01-design-process/README.md#design-the-decision-and-its-interfaces).

<!-- unit-reading-map -->

**In this unit**

[1. Reconcile a Batch Run and a Safe Retry](#lesson-27-1-1-part-1) · [2. Work it out · Reconcile batch outputs after retrying a previously processed input](#lesson-27-1-1-part-2) · [3. Model and app · How could a retry accidentally add a second copy of an existing event?](#lesson-27-1-1-part-3) · [Practice and answers](#lesson-27-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 27.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 3 of 10 in this chapter**
> 📍 Course step 436 of 579 · Current lesson 27.1.1
>
> **[Next → 27.2 Model Packaging and Serialization](../02-model-packaging-and-serialization/README.md#model-packaging-and-serialization)**
>
> [← Previous · 27.1 Deployment Patterns](README.md#deployment-patterns)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-1-1)

<!-- learning-navigation: end 27.1.1 top -->

</details>

<a id="lesson-27-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 27.1.1 / Steps 1–3 · Reconcile a Batch Run and a Safe Retry</strong></p>

<a id="lesson-27-1-1-step-1"></a>

## 1. Introduction: build intuition

Two processing attempts for one event should yield the intended number of final records. How many unique results should replay produce?

Repeated delivery of a call must not create another observed opportunity.

<a id="lesson-27-1-1-step-2"></a>

## 2. What it is and why it matters

A prediction ledger stores a stable request ID and a fingerprint of its payload. Replaying a record with the same ID and bytes reuses the recorded outcome. A changed payload for the same ID is a conflict. An unscored input remains a tracked reject.

**In the shared project.** Serving means applying an already fitted model to a new input. The client sends a request to a backend. Their application programming interface, or API, specifies the fields, response and error behavior.

<a id="lesson-27-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use request-time scoring when fresh input matters. Scheduled results may suffice when inputs are stable and the decision need not be immediate.

Reconcile event identities and versions after batch retries or partial failures.

<a id="lesson-27-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 27.1.1 / Steps 4–5 · Work it out · Reconcile batch outputs after retrying a previously processed input</strong></p>

<a id="lesson-27-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

**Miniature example.**

![ids = ['p1', 'p2', 'p1'] gives 2.](../../assets/figures/27-model-deployment-and-serving/01-deployment-patterns/figures/27-1-1.png)

Follow the input into the calculation. This counts distinct IDs only. The companion SQLite lab verifies payload equality, six accepted predictions, two rejects and delayed labels.

<a id="lesson-27-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two processing attempts for one event should yield the intended number of final records. Use this case to reconcile batch outputs after retrying a previously processed input.

**Worked reasoning.** Reconcile by event ID and version rather than by raw attempt count.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 27.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>ids</code> | <code>[&#x27;p1&#x27;, &#x27;p2&#x27;, &#x27;p1&#x27;]</code> |
| Terminal · final line | <code>2</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 27-model-deployment-and-serving/01-deployment-patterns/examples/27-1-1.py`. [Open the script](examples/27-1-1.py).

```python
ids = ['p1', 'p2', 'p1']
print(len(set(ids)))
```

Expected output

```text
2
```

<details markdown="1"><summary>Shared project comparison · identity</summary>

**Hand check on the call records.** Compare the two dates and event IDs before removing anything. Preserve both opportunities, keep them together in the split, and score both from their identical inputs.

From the course folder run `python projects/pre-call/course_cases.py identity`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (identity)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `observed_outcomes` = `[0, 1]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for row in train[2:4]:
        print(row["call_id"], row["customer_id"], row["prior_contacts"],
              row["channel"], row["subscribed_within_7d"])

</details>

<a id="lesson-27-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 27.1.1 / Steps 6–7 · Model and app · How could a retry accidentally add a second copy of an existing event?</strong></p>

<a id="lesson-27-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

Repeated delivery of a call must not create another observed opportunity. Reconcile source IDs after a retry.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-27-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Reconcile source IDs after a retry.

Two users can send the same model inputs for separate events. Their identical scores remain valid responses even if their later answers differ.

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

<a id="quiz-27-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `ids` to `['p2', 'p2']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-1-1.md) · [Fresh retry](practice/27-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-27-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Repeated delivery of a call must not create another observed opportunity. Reconcile source IDs after a retry.

**Check your understanding.** How could a retry accidentally add a second copy of an existing event?

**Try it.** A batch retry processes an already scored event. What should you reconcile at the end?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-27-1-1)

**You’re ready to continue when you can reconcile batch outputs after retrying a previously processed input** on the closing exercise and explain how you checked your answer.

**Next unit.** [27.2 · Model Packaging and Serialization](../02-model-packaging-and-serialization/README.md#model-packaging-and-serialization). There you will check that a saved model contains the information needed to prepare its input.

<!-- learning-navigation: start 27.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 3 of 10 in this chapter**
> 📍 Course step 436 of 579 · Current lesson 27.1.1
>
> **[Next → 27.2 Model Packaging and Serialization](../02-model-packaging-and-serialization/README.md#model-packaging-and-serialization)**
>
> [← Previous · 27.1 Deployment Patterns](README.md#deployment-patterns)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-1-1)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/01-deployment-patterns/figures/27-1-1.png)

<!-- learning-navigation: end 27.1.1 bottom -->
