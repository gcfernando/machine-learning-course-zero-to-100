<!-- node-id: 39.3; role: topic -->
# Required Capstones

**By the end of this unit, you can assemble capstone evidence for both predictive quality and service behavior.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) → 39.3 Required Capstones

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 39.3.1 | Section | [Classical ML and Decision-Making](01-classical-ml-and-decision-making.md#classical-ml-and-decision-making) |
| 39.3.2 | Section | [Local Production and Monitoring](02-local-production-and-monitoring.md#local-production-and-monitoring) |

**Build on the parent lesson.** [39 · Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) introduces how to provide evidence that another learner can use to check a claimed result.

**Before you start.** A capstone brings earlier skills together. A reviewer needs a record that links a claim to the exact input, procedure and observable result. [Revisit 31.5.1 · Document Portfolio Evidence](../../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence).

<!-- unit-reading-map -->

**In this unit**

[1. Required Capstones](#lesson-39-3-part-1) · [2. Work it out · Assemble capstone evidence for both predictive quality and service behavior](#lesson-39-3-part-2) · [3. Model and app · Can a carefully reported negative comparison count as a successful capstone?](#lesson-39-3-part-3) · [Practice and answers](#lesson-39-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 39.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 6 of 10 in this chapter**
> 📍 Course step 563 of 579 · Current lesson 39.3
>
> **[Next → 39.3.1 Classical ML and Decision-Making](01-classical-ml-and-decision-making.md#classical-ml-and-decision-making)**
>
> [← Previous · 39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](../02-reference-lessons/01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-3)

<!-- learning-navigation: end 39.3 top -->

</details>

<a id="lesson-39-3-part-1"></a>

<p class="lesson-band"><strong>Topic 39.3 / Steps 1–3 · Required Capstones</strong></p>

<a id="lesson-39-3-step-1"></a>

## 1. Introduction: build intuition

One held-out comparison shows how a model scores. What evidence would stop a capstone release?

A capstone can earn credit for reporting that a strong-looking model lost to the baseline on the chosen metric.

<a id="lesson-39-3-step-2"></a>

## 2. What it is and why it matters

A capstone must survive independent replay. Missing frozen evaluation or recovery evidence holds this teaching gate even when an average model score looks good. Use the linked scorecard to inspect artifacts and rerun checks.

**In the shared project.** A capstone combines previously learned skills in one project. Evidence of mastery includes a manual calculation, a working program, a check on new input and an account of the result's limits.

<a id="lesson-39-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the capstone to demonstrate transfer to a fresh case. If the check fails, revisit the specific skill it exposed before increasing the project scope.

Choose complementary capstones for predictive quality and operational behavior.

<a id="lesson-39-3-part-2"></a>

<p class="lesson-band"><strong>Topic 39.3 / Steps 4–5 · Work it out · Assemble capstone evidence for both predictive quality and service behavior</strong></p>

<a id="lesson-39-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![gates = [1, 0] gives hold.](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3.png)

Follow the input into the calculation. A gate passing makes a candidate eligible for review. It does not measure future operational performance.

<a id="lesson-39-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One held-out comparison shows how a model scores. Use this case to assemble capstone evidence for both predictive quality and service behavior.

**Worked reasoning.** One recorded request-response check shows what the service does. Keep both linked to the same model version.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 39.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>gates</code> | <code>[1, 0]</code> |
| Terminal · final line | <code>hold</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 39-mastery-assessments-and-capstones/03-required-capstones/examples/39-3.py`. [Open the script](examples/39-3.py).

```python
gates = [1, 0]
print('ready for review' if all(gates) else 'hold')
```

Expected output

```text
hold
```

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-39-3-part-3"></a>

<p class="lesson-band"><strong>Topic 39.3 / Steps 6–7 · Model and app · Can a carefully reported negative comparison count as a successful capstone?</strong></p>

<a id="lesson-39-3-step-6"></a>

## 6. Show how to apply the concept to a model

A capstone can earn credit for reporting that a strong-looking model lost to the baseline on the chosen metric.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-39-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A capstone can earn credit for reporting that a strong-looking model lost to the baseline on the chosen metric.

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

<a id="quiz-39-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `gates` to `[1, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-3.md) · [Fresh retry](practice/39-3.md). Move on when you can justify your output on a new case.

- [39.3.1 Classical ML and Decision-Making](01-classical-ml-and-decision-making.md)
- [39.3.2 Local Production and Monitoring](02-local-production-and-monitoring.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-39-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A capstone can earn credit for reporting that a strong-looking model lost to the baseline on the chosen metric.

**Check your understanding.** Can a carefully reported negative comparison count as a successful capstone?

**Try it.** Which two capstone artifacts let a reviewer evaluate both model quality and service behavior?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-39-3)

**You’re ready to continue when you can assemble capstone evidence for both predictive quality and service behavior** on the closing exercise and explain how you checked your answer.

**Next unit.** [39.3.1 · Classical ML and Decision-Making](01-classical-ml-and-decision-making.md#classical-ml-and-decision-making). There you will report probability improvement separately from a change in decisions.

<!-- learning-navigation: start 39.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 6 of 10 in this chapter**
> 📍 Course step 563 of 579 · Current lesson 39.3
>
> **[Next → 39.3.1 Classical ML and Decision-Making](01-classical-ml-and-decision-making.md#classical-ml-and-decision-making)**
>
> [← Previous · 39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](../02-reference-lessons/01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-3)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3.png)

<!-- learning-navigation: end 39.3 bottom -->
