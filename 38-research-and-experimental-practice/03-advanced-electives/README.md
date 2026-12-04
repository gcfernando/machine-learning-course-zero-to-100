<!-- node-id: 38.3; role: topic -->
# Advanced Electives

**By the end of this unit, you can decide whether a specialization has an appropriate observation and a testable objective.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [38 Research and Experimental Practice](../README.md#research-and-experimental-practice) → 38.3 Advanced Electives

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 38.3.1 | Section | [Geospatial ML](01-geospatial-ml.md#geospatial-ml) |
| 38.3.2 | Section | [Scientific ML](02-scientific-ml.md#scientific-ml) |
| 38.3.3 | Section | [Neuro-Symbolic ML](03-neuro-symbolic-ml.md#neuro-symbolic-ml) |

**Build on the parent lesson.** [38 · Research and Experimental Practice](../README.md#research-and-experimental-practice) introduces how to turn an exploratory improvement into a repeatable comparison.

**Before you start.** A protocol states in advance what you will compare and how. An independent result comes from evidence that did not select the original finding. [Revisit 15.6.1 · Selection Principles](../../15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/01-selection-principles.md#selection-principles).

<!-- unit-reading-map -->

**In this unit**

[1. Advanced Electives](#lesson-38-3-part-1) · [2. Work it out · Decide whether a specialization has an appropriate observation and a testable objective](#lesson-38-3-part-2) · [3. Model and app · What is the first question to ask when moving into a specialized scientific domain?](#lesson-38-3-part-3) · [Practice and answers](#lesson-38-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 38.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 6 of 9 in this chapter**
> 📍 Course step 554 of 579 · Current lesson 38.3
>
> **[Next → 38.3.1 Geospatial ML](01-geospatial-ml.md#geospatial-ml)**
>
> [← Previous · 38.2.1 Run an Ablation and Write a Negative-Results Report](../02-execute-and-report/01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-3)

<!-- learning-navigation: end 38.3 top -->

</details>

<a id="lesson-38-3-part-1"></a>

<p class="lesson-band"><strong>Topic 38.3 / Steps 1–3 · Advanced Electives</strong></p>

<a id="lesson-38-3-step-1"></a>

## 1. Introduction: build intuition

A specialist algorithm needs a quantity it can actually observe and an outcome it can test. Which held-out unit matches deployment?

Extending a method to another scientific setting requires identifying which assumptions the call data can actually check.

<a id="lesson-38-3-step-2"></a>

## 2. What it is and why it matters

A study deploying to unseen sites needs a site-disjoint test. Random records from nearby locations may share local conditions. Define the separation unit before sampling. The same principle can apply to patients, devices or time blocks.

**In the shared project.** An experiment fixes a question, comparison, measurement and evaluation procedure. A replication repeats a declared procedure. An ablation examines what changes when one component is removed under controlled conditions.

<a id="lesson-38-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use controlled comparisons for a research claim. When multiple things change, describe the result as a combined change until you can isolate its cause.

Choose a specialist elective when it addresses a real measurement or modeling requirement beyond the core task.

<a id="lesson-38-3-part-2"></a>

<p class="lesson-band"><strong>Topic 38.3 / Steps 4–5 · Work it out · Decide whether a specialization has an appropriate observation and a testable objective</strong></p>

<a id="lesson-38-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![test_sites = ['north'] gives ['north'].](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3.png)

Follow the input into the calculation. An empty intersection verifies disjoint site IDs. A spatial buffer may be necessary if site boundaries are close.

<a id="lesson-38-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A specialist algorithm needs a quantity it can actually observe and an outcome it can test. Use this case to decide whether a specialization has an appropriate observation and a testable objective.

**Worked reasoning.** A method’s name alone does not establish a useful extension of the call project.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 38.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>test_sites</code> | <code>[&#x27;north&#x27;]</code> |
| Terminal · final line | <code>[&#x27;north&#x27;]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 38-research-and-experimental-practice/03-advanced-electives/examples/38-3.py`. [Open the script](examples/38-3.py).

```python
test_sites = ['north']
train_sites={'east','north'}
print(sorted(train_sites.intersection(test_sites)))
```

Expected output

```text
['north']
```

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-38-3-part-3"></a>

<p class="lesson-band"><strong>Topic 38.3 / Steps 6–7 · Model and app · What is the first question to ask when moving into a specialized scientific domain?</strong></p>

<a id="lesson-38-3-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Extending a method to another scientific setting requires identifying which assumptions the call data can actually check.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-38-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Extending a method to another scientific setting requires identifying which assumptions the call data can actually check.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-38-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `test_sites` to `['west']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-3.md) · [Fresh retry](practice/38-3.md). Move on when you can justify your output on a new case.

- [38.3.1 Geospatial ML](01-geospatial-ml.md)
- [38.3.2 Scientific ML](02-scientific-ml.md)
- [38.3.3 Neuro-Symbolic ML](03-neuro-symbolic-ml.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-38-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Extending a method to another scientific setting requires identifying which assumptions the call data can actually check.

**Check your understanding.** What is the first question to ask when moving into a specialized scientific domain?

**Try it.** What makes a specialist method a defensible extension of the subscription project?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-38-3)

**You’re ready to continue when you can decide whether a specialization has an appropriate observation and a testable objective** on the closing exercise and explain how you checked your answer.

**Next unit.** [38.3.1 · Geospatial ML](01-geospatial-ml.md#geospatial-ml). There you will choose held-out areas when nearby geographic observations share conditions.

<!-- learning-navigation: start 38.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 6 of 9 in this chapter**
> 📍 Course step 554 of 579 · Current lesson 38.3
>
> **[Next → 38.3.1 Geospatial ML](01-geospatial-ml.md#geospatial-ml)**
>
> [← Previous · 38.2.1 Run an Ablation and Write a Negative-Results Report](../02-execute-and-report/01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-3)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3.png)

<!-- learning-navigation: end 38.3 bottom -->
