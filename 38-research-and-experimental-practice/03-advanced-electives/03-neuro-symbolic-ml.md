<!-- node-id: 38.3.3; role: section -->
# Neuro-Symbolic ML

**By the end of this unit, you can separate a fixed domain rule from a learned recommendation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [38 Research and Experimental Practice](../README.md#research-and-experimental-practice) → [38.3 Advanced Electives](README.md#advanced-electives) → 38.3.3 Neuro-Symbolic ML

**Build on the parent lesson.** [38.3 · Advanced Electives](README.md#advanced-electives) introduces how to decide whether a specialization has an appropriate observation and a testable objective.

**Before you start.** A protocol states in advance what you will compare and how. An independent result comes from evidence that did not select the original finding. [Revisit 15.6.1 · Selection Principles](../../15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/01-selection-principles.md#selection-principles).

<!-- unit-reading-map -->

**In this unit**

[1. Neuro-Symbolic ML](#lesson-38-3-3-part-1) · [2. Work it out · Separate a fixed domain rule from a learned recommendation](#lesson-38-3-3-part-2) · [3. Model and app · Which part of input handling uses an explicit rule, and which part learns from examples?](#lesson-38-3-3-part-3) · [Practice and answers](#lesson-38-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 38.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 9 of 9 in this chapter**
> 📍 Course step 557 of 579 · Current lesson 38.3.3
>
> **[Next → 39 Mastery Assessments and Capstones](../../39-mastery-assessments-and-capstones/README.md#mastery-assessments-and-capstones)**
>
> [← Previous · 38.3.2 Scientific ML](02-scientific-ml.md#scientific-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-3-3)

<!-- learning-navigation: end 38.3.3 top -->

</details>

<a id="lesson-38-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 38.3.3 / Steps 1–3 · Neuro-Symbolic ML</strong></p>

<a id="lesson-38-3-3-step-1"></a>

## 1. Introduction: build intuition

A negative count violates the input definition. How does a symbolic constraint alter a learned score?

Combine a fixed input-validity rule with a learned score.

<a id="lesson-38-3-3-step-2"></a>

## 2. What it is and why it matters

A learned model scores three candidate bins A, B and C by suitability. A handling rule restricts the allowed set. Choose the highest-scoring allowed bin. When rules exclude every bin, abstain and request human resolution. Keep rejected scores so the decision is auditable.

**In the shared project.** An experiment fixes a question, comparison, measurement and evaluation procedure. A replication repeats a declared procedure. An ablation examines what changes when one component is removed under controlled conditions.

<a id="lesson-38-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use controlled comparisons for a research claim. When multiple things change, describe the result as a combined change until you can isolate its cause.

Use symbolic rules for known constraints and a learned component for uncertain relationships.

<a id="lesson-38-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 38.3.3 / Steps 4–5 · Work it out · Separate a fixed domain rule from a learned recommendation</strong></p>

<a id="lesson-38-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![allowed = ['A', 'B'] gives B.](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-3.png)

Follow the input into the calculation. An incorrect constraint can systematically reject correct predictions. Log the applied rule and evaluate both errors and abstentions.

<a id="lesson-38-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A negative count violates the input definition. Use this case to separate a fixed domain rule from a learned recommendation.

**Worked reasoning.** Enforce that rule during validation before letting any learned scoring rule interpret the request.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 38.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>allowed</code> | <code>[&#x27;A&#x27;, &#x27;B&#x27;]</code> |
| Line 2 · <code>scores</code> | <code>{&#x27;A&#x27;: 0.4, &#x27;B&#x27;: 0.9, &#x27;C&#x27;: 0.7}</code> |
| Terminal · final line | <code>B</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 38-research-and-experimental-practice/03-advanced-electives/examples/38-3-3.py`. [Open the script](examples/38-3-3.py).

```python
allowed = ['A', 'B']
scores={'A':0.4,'B':0.9,'C':0.7}
print(max(allowed,key=scores.get) if allowed else 'abstain')
```

Expected output

```text
B
```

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

<a id="lesson-38-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 38.3.3 / Steps 6–7 · Model and app · Which part of input handling uses an explicit rule, and which part learns from examples?</strong></p>

<a id="lesson-38-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

Combine a fixed input-validity rule with a learned score. Keep the reason for a rejected input separate from the model's estimated probability.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-38-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Keep the reason for a rejected input separate from the model's estimated probability.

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

<a id="quiz-38-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `allowed` to `['C']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-3-3.md) · [Fresh retry](practice/38-3-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-38-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Combine a fixed input-validity rule with a learned score. Keep the reason for a rejected input separate from the model's estimated probability.

**Check your understanding.** Which part of input handling uses an explicit rule, and which part learns from examples?

**Try it.** A learned recommendation conflicts with a declared rule prohibiting negative counts. Which stage should enforce that rule?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-38-3-3)

**You’re ready to continue when you can separate a fixed domain rule from a learned recommendation** on the closing exercise and explain how you checked your answer.

**Next unit.** [39 · Mastery Assessments and Capstones](../../39-mastery-assessments-and-capstones/README.md#mastery-assessments-and-capstones). There you will provide evidence that another learner can use to check a claimed result.

<!-- learning-navigation: start 38.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 9 of 9 in this chapter**
> 📍 Course step 557 of 579 · Current lesson 38.3.3
>
> **[Next → 39 Mastery Assessments and Capstones](../../39-mastery-assessments-and-capstones/README.md#mastery-assessments-and-capstones)**
>
> [← Previous · 38.3.2 Scientific ML](02-scientific-ml.md#scientific-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-3-3)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-3.png)

<!-- learning-navigation: end 38.3.3 bottom -->
