<!-- node-id: 39.4.1; role: section -->
# Demonstrate Transfer in a Chosen Domain

**By the end of this unit, you can state what a small transfer experiment supports when a candidate ties its baseline.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) → [39.4 Specialization Projects](README.md#specialization-projects) → 39.4.1 Demonstrate Transfer in a Chosen Domain

**Build on the parent lesson.** [39.4 · Specialization Projects](README.md#specialization-projects) introduces how to identify what changes and what stays comparable in a domain capstone.

**Before you start.** A capstone brings earlier skills together. A reviewer needs a record that links a claim to the exact input, procedure and observable result. [Revisit 31.5.1 · Document Portfolio Evidence](../../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence).

<!-- unit-reading-map -->

**In this unit**

[1. Demonstrate Transfer in a Chosen Domain](#lesson-39-4-1-part-1) · [2. Work it out · State what a small transfer experiment supports when a candidate ties its baseline](#lesson-39-4-1-part-2) · [3. Model and app · How could the idea of group-disjoint evaluation transfer to images, speech or text?](#lesson-39-4-1-part-3) · [Practice and answers](#lesson-39-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 39.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 10 of 10 in this chapter**
> 📍 Course step 567 of 579 · Current lesson 39.4.1
>
> **[Next → 40 Clean your first dataset](../../40-clean-your-first-dataset/README.md#clean-your-first-dataset)**
>
> [← Previous · 39.4 Specialization Projects](README.md#specialization-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-4-1)

<!-- learning-navigation: end 39.4.1 top -->

</details>

<a id="lesson-39-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 39.4.1 / Steps 1–3 · Demonstrate Transfer in a Chosen Domain</strong></p>

<a id="lesson-39-4-1-step-1"></a>

## 1. Introduction: build intuition

If three checked cases tie, report that tie on those cases. Can a claimed improvement survive a new domain?

Show what transfers from grouped call evaluation and what must change when the new domain groups by speaker, document or scene.

<a id="lesson-39-4-1-step-2"></a>

## 2. What it is and why it matters

Compare a transferred rule against a site-specific baseline at each origin. Keep the paired errors for inspection. Positive differences indicate lower error under the transferred rule.

**In the shared project.** A capstone combines previously learned skills in one project. Evidence of mastery includes a manual calculation, a working program, a check on new input and an account of the result's limits.

<a id="lesson-39-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the capstone to demonstrate transfer to a fresh case. If the check fails, revisit the specific skill it exposed before increasing the project scope.

Demonstrate transfer against a domain baseline even when the comparison yields a tie or negative result.

<a id="lesson-39-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 39.4.1 / Steps 4–5 · Work it out · State what a small transfer experiment supports when a candidate ties its baseline</strong></p>

<a id="lesson-39-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![errors = [2, 4, 3] gives [1, 1, 1].](../../assets/figures/39-mastery-assessments-and-capstones/04-specialization-projects/figures/39-4-1.png)

Follow the input into the calculation. Report failures as well as improvements. Few origins give weak evidence about generalization.

<a id="lesson-39-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If three checked cases tie, report that tie on those cases. Use this case to state what a small transfer experiment supports when a candidate ties its baseline.

**Worked reasoning.** A claim of general superiority would require a broader independent comparison.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 39.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>errors</code> | <code>[2, 4, 3]</code> |
| Line 2 · <code>base</code> | <code>[3, 5, 4]</code> |
| Terminal · final line | <code>[1, 1, 1]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 39-mastery-assessments-and-capstones/04-specialization-projects/examples/39-4-1.py`. [Open the script](examples/39-4-1.py).

```python
errors = [2, 4, 3]
base=[3,5,4]
print([b-e for b,e in zip(base,errors)])
```

Expected output

```text
[1, 1, 1]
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

<a id="lesson-39-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 39.4.1 / Steps 6–7 · Model and app · How could the idea of group-disjoint evaluation transfer to images, speech or text?</strong></p>

<a id="lesson-39-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

Show what transfers from grouped call evaluation and what must change when the new domain groups by speaker, document or scene.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-39-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Show what transfers from grouped call evaluation and what must change when the new domain groups by speaker, document or scene.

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

<a id="quiz-39-4-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `errors` to `[3, 5, 4]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-4-1.md) · [Fresh retry](practice/39-4-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-39-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Show what transfers from grouped call evaluation and what must change when the new domain groups by speaker, document or scene.

**Check your understanding.** How could the idea of group-disjoint evaluation transfer to images, speech or text?

**Try it.** In a transfer experiment, the new method ties the domain baseline on all three checked cases. What should the capstone conclude?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-39-4-1)

**You’re ready to continue when you can state what a small transfer experiment supports when a candidate ties its baseline** on the closing exercise and explain how you checked your answer.

**Next unit.** [40 · Clean Your First Dataset](../../40-clean-your-first-dataset/README.md#clean-your-first-dataset). There you will account for every input record when cleaning a messy dataset.

<!-- learning-navigation: start 39.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 10 of 10 in this chapter**
> 📍 Course step 567 of 579 · Current lesson 39.4.1
>
> **[Next → 40 Clean your first dataset](../../40-clean-your-first-dataset/README.md#clean-your-first-dataset)**
>
> [← Previous · 39.4 Specialization Projects](README.md#specialization-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-4-1)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/04-specialization-projects/figures/39-4-1.png)

<!-- learning-navigation: end 39.4.1 bottom -->
