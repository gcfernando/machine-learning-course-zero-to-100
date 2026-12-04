<!-- node-id: 39.2; role: topic -->
# Reference Lessons

**By the end of this unit, you can check that a reference lesson’s worked example prepares you for its practice task.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) → 39.2 Reference Lessons

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 39.2.1 | Section | [Demonstrate Intuition, Manual Work, Code and Transfer](01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer) |

**Build on the parent lesson.** [39 · Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) introduces how to provide evidence that another learner can use to check a claimed result.

**Before you start.** A capstone brings earlier skills together. A reviewer needs a record that links a claim to the exact input, procedure and observable result. [Revisit 31.5.1 · Document Portfolio Evidence](../../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence).

<!-- unit-reading-map -->

**In this unit**

[1. Reference Lessons](#lesson-39-2-part-1) · [2. Work it out · Check that a reference lesson’s worked example prepares you for its practice task](#lesson-39-2-part-2) · [3. Model and app · How can a slide or lesson connect a probability with a real request and action?](#lesson-39-2-part-3) · [Practice and answers](#lesson-39-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 39.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 4 of 10 in this chapter**
> 📍 Course step 561 of 579 · Current lesson 39.2
>
> **[Next → 39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer)**
>
> [← Previous · 39.1.1 Show Progress at Each Stage](../01-readiness-and-spaced-review/01-show-progress-at-each-stage.md#show-progress-at-each-stage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-2)

<!-- learning-navigation: end 39.2 top -->

</details>

<a id="lesson-39-2-part-1"></a>

<p class="lesson-band"><strong>Topic 39.2 / Steps 1–3 · Reference Lessons</strong></p>

<a id="lesson-39-2-step-1"></a>

## 1. Introduction: build intuition

In the sample, the worked case holds the fitted age bounds fixed. How do you diagnose an incorrect reference answer?

Show a concrete request, convert its probability to a percentage and explain the role of the threshold.

<a id="lesson-39-2-step-2"></a>

## 2. What it is and why it matters

A learner predicts that a threshold will accept two of three rows. Trace individual scores against an inclusive threshold. A score exactly on the threshold is a useful diagnostic case.

**In the shared project.** A capstone combines previously learned skills in one project. Evidence of mastery includes a manual calculation, a working program, a check on new input and an account of the result's limits.

<a id="lesson-39-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the capstone to demonstrate transfer to a fresh case. If the check fails, revisit the specific skill it exposed before increasing the project scope.

Use a reference lesson to judge the connection between intuition, worked evidence and the final task.

<a id="lesson-39-2-part-2"></a>

<p class="lesson-band"><strong>Topic 39.2 / Steps 4–5 · Work it out · Check that a reference lesson’s worked example prepares you for its practice task</strong></p>

<a id="lesson-39-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![cutoff = 0.5 gives [0, 1, 1].](../../assets/figures/39-mastery-assessments-and-capstones/02-reference-lessons/figures/39-2.png)

Follow the input into the calculation. Explain how the chosen comparison handles equality before reading the output.

<a id="lesson-39-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** In the sample, the worked case holds the fitted age bounds fixed. Use this case to check that a reference lesson’s worked example prepares you for its practice task.

**Worked reasoning.** The practice changes the age and still asks the reader to use those same bounds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 39.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>cutoff</code> | <code>0.5</code> |
| Line 2 · <code>scores</code> | <code>[0.2, 0.5, 0.8]</code> |
| Terminal · final line | <code>[0, 1, 1]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 39-mastery-assessments-and-capstones/02-reference-lessons/examples/39-2.py`. [Open the script](examples/39-2.py).

```python
cutoff = 0.5
scores=[0.2,0.5,0.8]
print([int(s>=cutoff) for s in scores])
```

Expected output

```text
[0, 1, 1]
```

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-39-2-part-3"></a>

<p class="lesson-band"><strong>Topic 39.2 / Steps 6–7 · Model and app · How can a slide or lesson connect a probability with a real request and action?</strong></p>

<a id="lesson-39-2-step-6"></a>

## 6. Show how to apply the concept to a model

Show a concrete request, convert its probability to a percentage and explain the role of the threshold.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-39-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Show a concrete request, convert its probability to a percentage and explain the role of the threshold.

The browser rounds only for display. The backend compares the unrounded probability to the saved cutoff before returning the action.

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

<a id="quiz-39-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `cutoff` to `0.6`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-2.md) · [Fresh retry](practice/39-2.md). Move on when you can justify your output on a new case.

- [39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](01-demonstrate-intuition-manual-work-code-and-transfer.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-39-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Show a concrete request, convert its probability to a percentage and explain the role of the threshold.

**Check your understanding.** How can a slide or lesson connect a probability with a real request and action?

**Try it.** What feature of the sample lesson would tell you its out-of-range exercise tests the intended concept?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-39-2)

**You’re ready to continue when you can check that a reference lesson’s worked example prepares you for its practice task** on the closing exercise and explain how you checked your answer.

**Next unit.** [39.2.1 · Demonstrate Intuition, Manual Work, Code and Transfer](01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer). There you will transfer a fitted transformation to a new constructed input.

<!-- learning-navigation: start 39.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 4 of 10 in this chapter**
> 📍 Course step 561 of 579 · Current lesson 39.2
>
> **[Next → 39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer)**
>
> [← Previous · 39.1.1 Show Progress at Each Stage](../01-readiness-and-spaced-review/01-show-progress-at-each-stage.md#show-progress-at-each-stage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-2)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/02-reference-lessons/figures/39-2.png)

<!-- learning-navigation: end 39.2 bottom -->
