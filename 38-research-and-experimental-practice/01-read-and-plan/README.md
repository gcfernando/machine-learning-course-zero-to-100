<!-- node-id: 38.1; role: topic -->
# Read and Plan

**By the end of this unit, you can list the conditions needed to interpret a replication attempt.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [38 Research and Experimental Practice](../README.md#research-and-experimental-practice) → 38.1 Read and Plan

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 38.1.1 | Section | [Turn a Claim Into a Replication Protocol](01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol) |

**Build on the parent lesson.** [38 · Research and Experimental Practice](../README.md#research-and-experimental-practice) introduces how to turn an exploratory improvement into a repeatable comparison.

**Before you start.** A protocol states in advance what you will compare and how. An independent result comes from evidence that did not select the original finding. [Revisit 15.6.1 · Selection Principles](../../15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/01-selection-principles.md#selection-principles).

<!-- unit-reading-map -->

**In this unit**

[1. Read and Plan](#lesson-38-1-part-1) · [2. Work it out · List the conditions needed to interpret a replication attempt](#lesson-38-1-part-2) · [3. Model and app · What should be written down before looking at the final score?](#lesson-38-1-part-3) · [Practice and answers](#lesson-38-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 38.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 2 of 9 in this chapter**
> 📍 Course step 550 of 579 · Current lesson 38.1
>
> **[Next → 38.1.1 Turn a Claim Into a Replication Protocol](01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol)**
>
> [← Previous · 38 Research and Experimental Practice](../README.md#research-and-experimental-practice)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-1)

<!-- learning-navigation: end 38.1 top -->

</details>

<a id="lesson-38-1-part-1"></a>

<p class="lesson-band"><strong>Topic 38.1 / Steps 1–3 · Read and Plan</strong></p>

<a id="lesson-38-1-step-1"></a>

## 1. Introduction: build intuition

If a result differs, compare data versions, splits, implementation and metrics before concluding that the proposed method fails. What would count as a successful replication?

Write the dataset version, split, metric and comparison plan before inspecting results.

<a id="lesson-38-1-step-2"></a>

## 2. What it is and why it matters

Freeze the task, evaluation population, baseline, randomization and acceptance range before running a study. A replication repeats an existing claim. Adding a new population or a different model asks an extension question. Register it separately before seeing its outcome.

**In the shared project.** An experiment fixes a question, comparison, measurement and evaluation procedure. A replication repeats a declared procedure. An ablation examines what changes when one component is removed under controlled conditions.

<a id="lesson-38-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use controlled comparisons for a research claim. When multiple things change, describe the result as a combined change until you can isolate its cause.

Plan the population, baseline, metric and comparison budget before inspecting the final results.

<a id="lesson-38-1-part-2"></a>

<p class="lesson-band"><strong>Topic 38.1 / Steps 4–5 · Work it out · List the conditions needed to interpret a replication attempt</strong></p>

<a id="lesson-38-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![observed = 0.72 gives True.](../../assets/figures/38-research-and-experimental-practice/01-read-and-plan/figures/38-1.png)

Follow the input into the calculation. The toy interval is a declared criterion. A result above it still lies outside the specified replication target.

<a id="lesson-38-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If a result differs, compare data versions, splits, implementation and metrics before concluding that the proposed method fails. Use this case to list the conditions needed to interpret a replication attempt.

**Worked reasoning.** A changed target already changes the experiment.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 38.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>observed</code> | <code>0.72</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 38-research-and-experimental-practice/01-read-and-plan/examples/38-1.py`. [Open the script](examples/38-1.py).

```python
observed = 0.72
print(0.70<=observed<=0.75)
```

Expected output

```text
True
```

**Literature reviews.** Write down the search question, inclusion criteria and evidence table before comparing papers. Two evaluations on different populations can disagree without either paper containing an arithmetic error.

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

<a id="lesson-38-1-part-3"></a>

<p class="lesson-band"><strong>Topic 38.1 / Steps 6–7 · Model and app · What should be written down before looking at the final score?</strong></p>

<a id="lesson-38-1-step-6"></a>

## 6. Show how to apply the concept to a model

Write the dataset version, split, metric and comparison plan before inspecting results. Record why later customers form the test.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-38-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Record why later customers form the test.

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

<a id="quiz-38-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `observed` to `0.65`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-1.md) · [Fresh retry](practice/38-1.md). Move on when you can justify your output on a new case.

- [38.1.1 Turn a Claim Into a Replication Protocol](01-turn-a-claim-into-a-replication-protocol.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-38-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Write the dataset version, split, metric and comparison plan before inspecting results. Record why later customers form the test.

**Check your understanding.** What should be written down before looking at the final score?

**Try it.** Before reproducing a reported improvement, which details would let you distinguish a modeling difference from a data difference?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-38-1)

**You’re ready to continue when you can list the conditions needed to interpret a replication attempt** on the closing exercise and explain how you checked your answer.

**Next unit.** [38.1.1 · Turn a Claim Into a Replication Protocol](01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol). There you will state a falsifiable prediction about a model comparison.

<!-- learning-navigation: start 38.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 2 of 9 in this chapter**
> 📍 Course step 550 of 579 · Current lesson 38.1
>
> **[Next → 38.1.1 Turn a Claim Into a Replication Protocol](01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol)**
>
> [← Previous · 38 Research and Experimental Practice](../README.md#research-and-experimental-practice)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-1)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/01-read-and-plan/figures/38-1.png)

<!-- learning-navigation: end 38.1 bottom -->
