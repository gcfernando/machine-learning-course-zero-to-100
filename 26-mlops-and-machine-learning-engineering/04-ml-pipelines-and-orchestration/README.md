<!-- node-id: 26.4; role: topic -->
# ML Pipelines and Orchestration
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [26 MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) → 26.4 ML Pipelines and Orchestration

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 26.4.1 | Section | [Evolve a Data Contract Safely](01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely) |

<!-- unit-reading-map -->

**In this unit**

[1. ML Pipelines and Orchestration](#lesson-26-4-part-1) · [2. ML Pipelines and Orchestration](#lesson-26-4-part-2) · [3. Why put preprocessing, fitting, calibration and policy selection in a fixed order?](#lesson-26-4-part-3) · [Practice and answers](#lesson-26-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 26.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 6 of 11 in this chapter**
> 📍 Course step 428 of 579 · Current lesson 26.4
>
> **[Next → 26.4.1 Evolve a Data Contract Safely](01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely)**
>
> [← Previous · 26.3 Versioning and Reproducibility](../03-versioning-and-reproducibility/README.md#versioning-and-reproducibility)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-4)

<!-- learning-navigation: end 26.4 top -->

</details>

<a id="lesson-26-4-part-1"></a>

<p class="lesson-band"><strong>Topic 26.4 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-26-4-step-1"></a>

## 1. Introduction: build intuition

Which pipeline steps become stale after the training data change?

Put cleaning, fitting, calibration and policy selection in their declared order. In the worked program, start with <code>changed</code> at <code>&#x27;raw&#x27;</code>. Follow that value to the result in step 5.

<a id="lesson-26-4-step-2"></a>

## 2. What it is and why it matters

A feature build depends on the raw snapshot, and fitting depends on that feature build. The deployed result also depends on fit. Changing the training snapshot invalidates every downstream cache derived from it. Key each task on its inputs and code version.

**In the shared project.** Machine-learning operations, often called MLOps, covers the repeatable work of training, checking, releasing and maintaining a model. An artifact is a saved output such as the approved parameters.

<a id="lesson-26-4-step-3"></a>

## 3. When and where to use it

Use ordered pipeline stages with visible failure states when later artifacts depend on earlier checks.

<a id="lesson-26-4-part-2"></a>

<p class="lesson-band"><strong>Topic 26.4 / Steps 4–5 · ML Pipelines and Orchestration</strong></p>

<a id="lesson-26-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![changed = 'raw' gives ['raw', 'features', 'fit', 'evaluate'].](../../assets/figures/26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/figures/26-4.png)

Follow the input into the calculation. This example is a linear pipeline. In a dependency graph, invalidate only descendants of changed inputs.

<a id="lesson-26-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 26.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>changed</code> | <code>&#x27;raw&#x27;</code> |
| Line 2 · <code>order</code> | <code>[&#x27;raw&#x27;, &#x27;features&#x27;, &#x27;fit&#x27;, &#x27;evaluate&#x27;]</code> |
| Terminal · final line | <code>[&#x27;raw&#x27;, &#x27;features&#x27;, &#x27;fit&#x27;, &#x27;evaluate&#x27;]</code> |

**Run the miniature calculation.**

From the course folder run `python 26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/examples/26-4.py`. [Open the script](examples/26-4.py).

```python
changed = 'raw'
order=['raw','features','fit','evaluate']
print(order[order.index(changed):])
```

Expected output

```text
['raw', 'features', 'fit', 'evaluate']
```

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-26-4-part-3"></a>

<p class="lesson-band"><strong>Topic 26.4 / Steps 6–7 · Why put preprocessing, fitting, calibration and policy selection in a fixed order?</strong></p>

<a id="lesson-26-4-step-6"></a>

## 6. Show how to apply the concept to a model

Put cleaning, fitting, calibration and policy selection in their declared order. Each stage has a distinct permitted set of customers.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-26-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Each stage has a distinct permitted set of customers.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-26-4"></a>

## Practical quiz

> [!TIP]
> Change `changed` to `'features'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-4.md) · [Fresh retry](practice/26-4.md). Move on when you can justify your output on a new case.

- [26.4.1 Evolve a Data Contract Safely](01-evolve-a-data-contract-safely.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-26-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Put cleaning, fitting, calibration and policy selection in their declared order. Each stage has a distinct permitted set of customers.

**Check your understanding.** Why put preprocessing, fitting, calibration and policy selection in a fixed order?

**Try it.** If model approval fails, should the pipeline still promote a newly written artifact?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-26-4)

**Continue.** [26.4.1 · Evolve a Data Contract Safely](01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely). A fourth request field currently fails validation. Introducing it as a new feature would require an explicit contract and model version.

<!-- learning-navigation: start 26.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 6 of 11 in this chapter**
> 📍 Course step 428 of 579 · Current lesson 26.4
>
> **[Next → 26.4.1 Evolve a Data Contract Safely](01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely)**
>
> [← Previous · 26.3 Versioning and Reproducibility](../03-versioning-and-reproducibility/README.md#versioning-and-reproducibility)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-4)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/figures/26-4.png)

<!-- learning-navigation: end 26.4 bottom -->
