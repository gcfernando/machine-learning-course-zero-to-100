<!-- node-id: 31.5.1; role: section -->
# Document Portfolio Evidence

**By the end of this unit, you can link portfolio evidence to the exact data and program that produced it.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [31 Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications) → [31.5 Building a Portfolio and Professional Practice](README.md#building-a-portfolio-and-professional-practice) → 31.5.1 Document Portfolio Evidence

**Build on the parent lesson.** [31.5 · Building a Portfolio and Professional Practice](README.md#building-a-portfolio-and-professional-practice) introduces how to present a result alongside the information needed to judge it.

**Before you start.** A baseline is a simple reference method. A repeatable project includes the inputs, runnable steps, outputs and a defined comparison. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Document Portfolio Evidence](#lesson-31-5-1-part-1) · [2. Work it out · Link portfolio evidence to the exact data and program that produced it](#lesson-31-5-1-part-2) · [3. Model and app · How can a reader reproduce the result illustrated by a particular screenshot?](#lesson-31-5-1-part-3) · [Practice and answers](#lesson-31-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 31.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 31 · 7 of 7 in this chapter**
> 📍 Course step 493 of 579 · Current lesson 31.5.1
>
> **[Next → 32 Getting started from zero](../../32-getting-started-from-zero/README.md#getting-started-from-zero)**
>
> [← Previous · 31.5 Building a Portfolio and Professional Practice](README.md#building-a-portfolio-and-professional-practice)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-31-5-1)

<!-- learning-navigation: end 31.5.1 top -->

</details>

<a id="lesson-31-5-1-part-1"></a>

<p class="lesson-band"><strong>Section 31.5.1 / Steps 1–3 · Document Portfolio Evidence</strong></p>

<a id="lesson-31-5-1-step-1"></a>

## 1. Introduction: build intuition

A screenshot shows an output but cannot identify its source rows. Is a metric traceable to a recorded evaluation?

A portfolio reader should be able to reproduce the specific version behind a screenshot and check it with a named input.

<a id="lesson-31-5-1-step-2"></a>

## 2. What it is and why it matters

Suppose the portfolio reports four correct predictions out of five. Compare the stated numerator against the row-level run output. If the run contains three correct cases, revise the report before sharing. A negative result can still demonstrate useful project judgment.

**In the shared project.** A project connects one decision to a dataset, a repeatable procedure, an evaluation and a usable result. Its evidence should identify the exact inputs, method and outcome someone else can check.

<a id="lesson-31-5-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Build the smallest project that tests your claim. Add deployment or monitoring work when the claim requires evidence about operational behavior.

Keep inputs, versions and commands alongside a figure when a reviewer will need to verify the evidence.

<a id="lesson-31-5-1-part-2"></a>

<p class="lesson-band"><strong>Section 31.5.1 / Steps 4–5 · Work it out · Link portfolio evidence to the exact data and program that produced it</strong></p>

<a id="lesson-31-5-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![correct = 4 gives True 0.8.](../../assets/figures/31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/figures/31-5-1.png)

Follow the input into the calculation. A higher-than-reported metric still means the claim and evidence differ. Identify the revision instead of silently substituting numbers.

<a id="lesson-31-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A screenshot shows an output but cannot identify its source rows. Use this case to link portfolio evidence to the exact data and program that produced it.

**Worked reasoning.** Attach the input version, run command and output record so the claim can be checked.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 31.5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>correct</code> | <code>4</code> |
| Terminal · final line | <code>True 0.8</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/examples/31-5-1.py`. [Open the script](examples/31-5-1.py).

```python
correct = 4
print(correct==4,correct/5)
```

Expected output

```text
True 0.8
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

<a id="lesson-31-5-1-part-3"></a>

<p class="lesson-band"><strong>Section 31.5.1 / Steps 6–7 · Model and app · How can a reader reproduce the result illustrated by a particular screenshot?</strong></p>

<a id="lesson-31-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

A portfolio reader should be able to reproduce the specific version behind a screenshot and check it with a named input.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-31-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A portfolio reader should be able to reproduce the specific version behind a screenshot and check it with a named input.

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

<a id="quiz-31-5-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `correct` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/31-5-1.md) · [Fresh retry](practice/31-5-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-31-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A portfolio reader should be able to reproduce the specific version behind a screenshot and check it with a named input.

**Check your understanding.** How can a reader reproduce the result illustrated by a particular screenshot?

**Try it.** A reviewer can run your code but cannot identify which dataset generated the screenshot. Which missing artifacts would you add?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-31-5-1)

**You’re ready to continue when you can link portfolio evidence to the exact data and program that produced it** on the closing exercise and explain how you checked your answer.

**Next unit.** [32 · Getting Started From Zero](../../32-getting-started-from-zero/README.md#getting-started-from-zero). There you will run a supplied prediction and explain what the displayed number means.

<!-- learning-navigation: start 31.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 31 · 7 of 7 in this chapter**
> 📍 Course step 493 of 579 · Current lesson 31.5.1
>
> **[Next → 32 Getting started from zero](../../32-getting-started-from-zero/README.md#getting-started-from-zero)**
>
> [← Previous · 31.5 Building a Portfolio and Professional Practice](README.md#building-a-portfolio-and-professional-practice)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-31-5-1)
> 🔎 [Open full-size figure](../../assets/figures/31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/figures/31-5-1.png)

<!-- learning-navigation: end 31.5.1 bottom -->
