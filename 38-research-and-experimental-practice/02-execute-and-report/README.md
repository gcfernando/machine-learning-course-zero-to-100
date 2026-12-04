<!-- node-id: 38.2; role: topic -->
# Execute and Report

**By the end of this unit, you can report a reproduction even when the improvement is smaller than expected.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [38 Research and Experimental Practice](../README.md#research-and-experimental-practice) → 38.2 Execute and Report

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 38.2.1 | Section | [Run an Ablation and Write a Negative-Results Report](01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report) |

**Build on the parent lesson.** [38 · Research and Experimental Practice](../README.md#research-and-experimental-practice) introduces how to turn an exploratory improvement into a repeatable comparison.

**Before you start.** A protocol states in advance what you will compare and how. An independent result comes from evidence that did not select the original finding. [Revisit 15.6.1 · Selection Principles](../../15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/01-selection-principles.md#selection-principles).

<!-- unit-reading-map -->

**In this unit**

[1. Execute and Report](#lesson-38-2-part-1) · [2. Work it out · Report a reproduction even when the improvement is smaller than expected](#lesson-38-2-part-2) · [3. Model and app · Which evidence should accompany a negative result?](#lesson-38-2-part-3) · [Practice and answers](#lesson-38-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 38.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 4 of 9 in this chapter**
> 📍 Course step 552 of 579 · Current lesson 38.2
>
> **[Next → 38.2.1 Run an Ablation and Write a Negative-Results Report](01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report)**
>
> [← Previous · 38.1.1 Turn a Claim Into a Replication Protocol](../01-read-and-plan/01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-2)

<!-- learning-navigation: end 38.2 top -->

</details>

<a id="lesson-38-2-part-1"></a>

<p class="lesson-band"><strong>Topic 38.2 / Steps 1–3 · Execute and Report</strong></p>

<a id="lesson-38-2-step-1"></a>

## 1. Introduction: build intuition

Record the observed difference, uncertainty and departures from the original protocol. Is the improvement paired across seeds?

Report the baseline, the new result and their difference even when the experiment disappoints.

<a id="lesson-38-2-step-2"></a>

## 2. What it is and why it matters

Two methods run on identical splits and seeds. Subtract the baseline score for each matched run before aggregating. Show all differences so readers can see variation and sign reversals. In a repeated split design the runs may still be dependent.

**In the shared project.** An experiment fixes a question, comparison, measurement and evaluation procedure. A replication repeats a declared procedure. An ablation examines what changes when one component is removed under controlled conditions.

<a id="lesson-38-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use controlled comparisons for a research claim. When multiple things change, describe the result as a combined change until you can isolate its cause.

Report discrepancies and unsuccessful comparisons whenever explaining an experimental result.

<a id="lesson-38-2-part-2"></a>

<p class="lesson-band"><strong>Topic 38.2 / Steps 4–5 · Work it out · Report a reproduction even when the improvement is smaller than expected</strong></p>

<a id="lesson-38-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![new_scores = [0.72, 0.68, 0.74] gives [0.02, -0.02, 0.04].](../../assets/figures/38-research-and-experimental-practice/02-execute-and-report/figures/38-2.png)

Follow the input into the calculation. A claim of universal improvement is contradicted by a negative difference on even one run.

<a id="lesson-38-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Record the observed difference, uncertainty and departures from the original protocol. Use this case to report a reproduction even when the improvement is smaller than expected.

**Worked reasoning.** A smaller or negative result is still evidence about the stated experiment.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 38.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>new_scores</code> | <code>[0.72, 0.68, 0.74]</code> |
| Terminal · final line | <code>[0.02, -0.02, 0.04]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 38-research-and-experimental-practice/02-execute-and-report/examples/38-2.py`. [Open the script](examples/38-2.py).

```python
new_scores = [0.72, 0.68, 0.74]
print([round(a-b,2) for a,b in zip(new_scores,[.7,.7,.7])])
```

Expected output

```text
[0.02, -0.02, 0.04]
```

**Reproducing experiments.** Capture the dataset snapshot, environment and command. A repeatable baseline provides a starting point for an extension with one changed factor. Keep the two results separately labeled.

**Statistical significance.** A small p-value refers to data at least as extreme under a particular null model and test. Compare the observed effect and uncertainty with a practical threshold as well. A tiny improvement can have little operational value.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-38-2-part-3"></a>

<p class="lesson-band"><strong>Topic 38.2 / Steps 6–7 · Model and app · Which evidence should accompany a negative result?</strong></p>

<a id="lesson-38-2-step-6"></a>

## 6. Show how to apply the concept to a model

Report the baseline, the new result and their difference even when the experiment disappoints.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-38-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Report the baseline, the new result and their difference even when the experiment disappoints.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="quiz-38-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `new_scores` to `[0.7, 0.7, 0.7]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-2.md) · [Fresh retry](practice/38-2.md). Move on when you can justify your output on a new case.

- [38.2.1 Run an Ablation and Write a Negative-Results Report](01-run-an-ablation-and-write-a-negative-results-report.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-38-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Report the baseline, the new result and their difference even when the experiment disappoints.

**Check your understanding.** Which evidence should accompany a negative result?

**Try it.** A reproduction gives a smaller improvement than expected. What should the report include?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-38-2)

**You’re ready to continue when you can report a reproduction even when the improvement is smaller than expected** on the closing exercise and explain how you checked your answer.

**Next unit.** [38.2.1 · Run an Ablation and Write a Negative-Results Report](01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report). There you will isolate one feature’s contribution with an ablation comparison.

<!-- learning-navigation: start 38.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 4 of 9 in this chapter**
> 📍 Course step 552 of 579 · Current lesson 38.2
>
> **[Next → 38.2.1 Run an Ablation and Write a Negative-Results Report](01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report)**
>
> [← Previous · 38.1.1 Turn a Claim Into a Replication Protocol](../01-read-and-plan/01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-2)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/02-execute-and-report/figures/38-2.png)

<!-- learning-navigation: end 38.2 bottom -->
