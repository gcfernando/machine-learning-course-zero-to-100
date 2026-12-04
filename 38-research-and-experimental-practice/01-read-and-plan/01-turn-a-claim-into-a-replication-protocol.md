<!-- node-id: 38.1.1; role: section -->
# Turn a Claim Into a Replication Protocol

**By the end of this unit, you can state a falsifiable prediction about a model comparison.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [38 Research and Experimental Practice](../README.md#research-and-experimental-practice) → [38.1 Read and Plan](README.md#read-and-plan) → 38.1.1 Turn a Claim Into a Replication Protocol

**Build on the parent lesson.** [38.1 · Read and Plan](README.md#read-and-plan) introduces how to list the conditions needed to interpret a replication attempt.

**Before you start.** A protocol states in advance what you will compare and how. An independent result comes from evidence that did not select the original finding. [Revisit 15.6.1 · Selection Principles](../../15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/01-selection-principles.md#selection-principles).

<!-- unit-reading-map -->

**In this unit**

[1. Turn a Claim Into a Replication Protocol](#lesson-38-1-1-part-1) · [2. Work it out · State a falsifiable prediction about a model comparison](#lesson-38-1-1-part-2) · [3. Model and app · What does a person need to reproduce the fitted result in a new environment?](#lesson-38-1-1-part-3) · [Practice and answers](#lesson-38-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 38.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 3 of 9 in this chapter**
> 📍 Course step 551 of 579 · Current lesson 38.1.1
>
> **[Next → 38.2 Execute and Report](../02-execute-and-report/README.md#execute-and-report)**
>
> [← Previous · 38.1 Read and Plan](README.md#read-and-plan)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-1-1)

<!-- learning-navigation: end 38.1.1 top -->

</details>

<a id="lesson-38-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 38.1.1 / Steps 1–3 · Turn a Claim Into a Replication Protocol</strong></p>

<a id="lesson-38-1-1-step-1"></a>

## 1. Introduction: build intuition

“The candidate has lower mean squared probability error than the constant baseline on these held-out customers” can fail. Did any evaluation examples enter training?

Fix the artifact, inputs and expected tolerance so a second person can reproduce the result with another installation.

<a id="lesson-38-1-1-step-2"></a>

## 2. What it is and why it matters

Match immutable sample IDs before a run. Repeated IDs reveal direct leakage. For images or text also check near-duplicates and shared sources, since different IDs can carry the same content. Record the version, seed, resource budget and failure rules.

**In the shared project.** An experiment fixes a question, comparison, measurement and evaluation procedure. A replication repeats a declared procedure. An ablation examines what changes when one component is removed under controlled conditions.

<a id="lesson-38-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use controlled comparisons for a research claim. When multiple things change, describe the result as a combined change until you can isolate its cause.

Write a falsifiable replication protocol before running someone else’s claimed improvement.

<a id="lesson-38-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 38.1.1 / Steps 4–5 · Work it out · State a falsifiable prediction about a model comparison</strong></p>

<a id="lesson-38-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![test_ids = ['c', 'd'] gives [].](../../assets/figures/38-research-and-experimental-practice/01-read-and-plan/figures/38-1-1.png)

Follow the input into the calculation. If the evaluation sample influenced training decisions, rebuild the split and report the incident.

<a id="lesson-38-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** “The candidate has lower mean squared probability error than the constant baseline on these held-out customers” can fail. Use this case to state a falsifiable prediction about a model comparison.

**Worked reasoning.** The baseline, metric and test group make the claim checkable.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 38.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>test_ids</code> | <code>[&#x27;c&#x27;, &#x27;d&#x27;]</code> |
| Terminal · final line | <code>[]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 38-research-and-experimental-practice/01-read-and-plan/examples/38-1-1.py`. [Open the script](examples/38-1-1.py).

```python
test_ids = ['c', 'd']
training={'a','b'}
print(sorted(training.intersection(test_ids)))
```

Expected output

```text
[]
```

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-38-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 38.1.1 / Steps 6–7 · Model and app · What does a person need to reproduce the fitted result in a new environment?</strong></p>

<a id="lesson-38-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

Fix the artifact, inputs and expected tolerance so a second person can reproduce the result with another installation.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-38-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Fix the artifact, inputs and expected tolerance so a second person can reproduce the result with another installation.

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

<a id="quiz-38-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `test_ids` to `['b', 'c']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-1-1.md) · [Fresh retry](practice/38-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-38-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Fix the artifact, inputs and expected tolerance so a second person can reproduce the result with another installation.

**Check your understanding.** What does a person need to reproduce the fitted result in a new environment?

**Try it.** State a falsifiable replication claim for the contact predictor.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-38-1-1)

**You’re ready to continue when you can state a falsifiable prediction about a model comparison** on the closing exercise and explain how you checked your answer.

**Next unit.** [38.2 · Execute and Report](../02-execute-and-report/README.md#execute-and-report). There you will report a reproduction even when the improvement is smaller than expected.

<!-- learning-navigation: start 38.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 3 of 9 in this chapter**
> 📍 Course step 551 of 579 · Current lesson 38.1.1
>
> **[Next → 38.2 Execute and Report](../02-execute-and-report/README.md#execute-and-report)**
>
> [← Previous · 38.1 Read and Plan](README.md#read-and-plan)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-1-1)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/01-read-and-plan/figures/38-1-1.png)

<!-- learning-navigation: end 38.1.1 bottom -->
