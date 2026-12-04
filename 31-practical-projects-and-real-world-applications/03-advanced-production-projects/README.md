<!-- node-id: 31.3; role: topic -->
# Advanced / Production Projects

**By the end of this unit, you can distinguish a working local demonstration from evidence needed for deployment.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [31 Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications) → 31.3 Advanced / Production Projects

**Build on the parent lesson.** [31 · Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications) introduces how to assemble evidence that lets another learner repeat one complete project.

**Before you start.** A baseline is a simple reference method. A repeatable project includes the inputs, runnable steps, outputs and a defined comparison. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Advanced / Production Projects](#lesson-31-3-part-1) · [2. Work it out · Distinguish a working local demonstration from evidence needed for deployment](#lesson-31-3-part-2) · [3. Model and app · What must a production-oriented portfolio example show in addition to an estimate?](#lesson-31-3-part-3) · [Practice and answers](#lesson-31-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 31.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 31 · 4 of 7 in this chapter**
> 📍 Course step 490 of 579 · Current lesson 31.3
>
> **[Next → 31.4 Real-World Application Areas](../04-real-world-application-areas/README.md#real-world-application-areas)**
>
> [← Previous · 31.2 Intermediate Projects](../02-intermediate-projects/README.md#intermediate-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-31-3)

<!-- learning-navigation: end 31.3 top -->

</details>

<a id="lesson-31-3-part-1"></a>

<p class="lesson-band"><strong>Topic 31.3 / Steps 1–3 · Advanced / Production Projects</strong></p>

<a id="lesson-31-3-step-1"></a>

## 1. Introduction: build intuition

A successful request shows one path works. What evidence makes a project production-ready?

Show reproducible inputs, saved transformations and a visible failure path before calling a prototype ready for a production review.

<a id="lesson-31-3-step-2"></a>

## 2. What it is and why it matters

The project requires a reproducible fit, schema validation and a rollback drill. A passing model metric addresses only part of the task. Count missing checks before deciding whether a candidate can ship.

**In the shared project.** A project connects one decision to a dataset, a repeatable procedure, an evaluation and a usable result. Its evidence should identify the exact inputs, method and outcome someone else can check.

<a id="lesson-31-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Build the smallest project that tests your claim. Add deployment or monitoring work when the claim requires evidence about operational behavior.

Use production-oriented exercises when recovery, ownership and monitoring can be tested under stated conditions.

<a id="lesson-31-3-part-2"></a>

<p class="lesson-band"><strong>Topic 31.3 / Steps 4–5 · Work it out · Distinguish a working local demonstration from evidence needed for deployment</strong></p>

<a id="lesson-31-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![checks = [True, True, False] gives 1.](../../assets/figures/31-practical-projects-and-real-world-applications/03-advanced-production-projects/figures/31-3.png)

Follow the input into the calculation. Name each missing capability and link to a repeatable command that demonstrates it.

<a id="lesson-31-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A successful request shows one path works. Use this case to distinguish a working local demonstration from evidence needed for deployment.

**Worked reasoning.** Test expected load, failure handling, monitoring and recovery under the intended environment before claiming operational readiness.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 31.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>checks</code> | <code>[True, True, False]</code> |
| Terminal · final line | <code>1</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 31-practical-projects-and-real-world-applications/03-advanced-production-projects/examples/31-3.py`. [Open the script](examples/31-3.py).

```python
checks = [True, True, False]
print(checks.count(False))
```

Expected output

```text
1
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

<a id="lesson-31-3-part-3"></a>

<p class="lesson-band"><strong>Topic 31.3 / Steps 6–7 · Model and app · What must a production-oriented portfolio example show in addition to an estimate?</strong></p>

<a id="lesson-31-3-step-6"></a>

## 6. Show how to apply the concept to a model

Show reproducible inputs, saved transformations and a visible failure path before calling a prototype ready for a production review.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-31-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Show reproducible inputs, saved transformations and a visible failure path before calling a prototype ready for a production review.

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

<a id="quiz-31-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `checks` to `[True, True, True]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/31-3.md) · [Fresh retry](practice/31-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-31-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Show reproducible inputs, saved transformations and a visible failure path before calling a prototype ready for a production review.

**Check your understanding.** What must a production-oriented portfolio example show in addition to an estimate?

**Try it.** The browser demo works on one laptop. What extra evidence would a production-oriented capstone need?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-31-3)

**You’re ready to continue when you can distinguish a working local demonstration from evidence needed for deployment** on the closing exercise and explain how you checked your answer.

**Next unit.** [31.4 · Real-World Application Areas](../04-real-world-application-areas/README.md#real-world-application-areas). There you will reframe the project for a new decision before reusing its machinery.

<!-- learning-navigation: start 31.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 31 · 4 of 7 in this chapter**
> 📍 Course step 490 of 579 · Current lesson 31.3
>
> **[Next → 31.4 Real-World Application Areas](../04-real-world-application-areas/README.md#real-world-application-areas)**
>
> [← Previous · 31.2 Intermediate Projects](../02-intermediate-projects/README.md#intermediate-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-31-3)
> 🔎 [Open full-size figure](../../assets/figures/31-practical-projects-and-real-world-applications/03-advanced-production-projects/figures/31-3.png)

<!-- learning-navigation: end 31.3 bottom -->
