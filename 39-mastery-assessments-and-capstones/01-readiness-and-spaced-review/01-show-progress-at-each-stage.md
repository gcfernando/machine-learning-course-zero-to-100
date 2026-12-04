<!-- node-id: 39.1.1; role: section -->
# Show Progress at Each Stage

**By the end of this unit, you can show progress with a small independently checkable task.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) → [39.1 Readiness and Spaced Review](README.md#readiness-and-spaced-review) → 39.1.1 Show Progress at Each Stage

**Build on the parent lesson.** [39.1 · Readiness and Spaced Review](README.md#readiness-and-spaced-review) introduces how to check whether you can apply a learned distinction after a delay.

**Before you start.** A capstone brings earlier skills together. A reviewer needs a record that links a claim to the exact input, procedure and observable result. [Revisit 31.5.1 · Document Portfolio Evidence](../../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence).

<!-- unit-reading-map -->

**In this unit**

[1. Show Progress at Each Stage](#lesson-39-1-1-part-1) · [2. Work it out · Show progress with a small independently checkable task](#lesson-39-1-1-part-2) · [3. Model and app · Which observable result shows more learning than a count of pages visited?](#lesson-39-1-1-part-3) · [Practice and answers](#lesson-39-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 39.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 3 of 10 in this chapter**
> 📍 Course step 560 of 579 · Current lesson 39.1.1
>
> **[Next → 39.2 Reference Lessons](../02-reference-lessons/README.md#reference-lessons)**
>
> [← Previous · 39.1 Readiness and Spaced Review](README.md#readiness-and-spaced-review)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-1-1)

<!-- learning-navigation: end 39.1.1 top -->

</details>

<a id="lesson-39-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 39.1.1 / Steps 1–3 · Show Progress at Each Stage</strong></p>

<a id="lesson-39-1-1-step-1"></a>

## 1. Introduction: build intuition

If the server returns 0.33, multiply by 100 to get 33%. What evidence demonstrates stage readiness?

Track progress using a reproducible result and a fresh probe rather than counting pages opened.

<a id="lesson-39-1-1-step-2"></a>

## 2. What it is and why it matters

For the split exercise keep a hand prediction, an executed result and an explanation on a fresh fixture. Link each item in your learning log. An empty field marks a capability to revisit.

**In the shared project.** A capstone combines previously learned skills in one project. Evidence of mastery includes a manual calculation, a working program, a check on new input and an account of the result's limits.

<a id="lesson-39-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the capstone to demonstrate transfer to a fresh case. If the check fails, revisit the specific skill it exposed before increasing the project scope.

Use separate checkpoints for setup, manual reasoning, execution and explanation.

<a id="lesson-39-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 39.1.1 / Steps 4–5 · Work it out · Show progress with a small independently checkable task</strong></p>

<a id="lesson-39-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![evidence = ['prediction', 'run'] gives ['transfer'].](../../assets/figures/39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/figures/39-1-1.png)

Follow the input into the calculation. A complete evidence record permits review. Read the actual artifacts before awarding credit.

<a id="lesson-39-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the server returns 0.33, multiply by 100 to get 33%. Use this case to show progress with a small independently checkable task.

**Worked reasoning.** Explain that one arithmetic step while pointing to the response and display.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 39.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>evidence</code> | <code>[&#x27;prediction&#x27;, &#x27;run&#x27;]</code> |
| Terminal · final line | <code>[&#x27;transfer&#x27;]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/examples/39-1-1.py`. [Open the script](examples/39-1-1.py).

```python
evidence = ['prediction', 'run']
print(sorted({'prediction','run','transfer'}-set(evidence)))
```

Expected output

```text
['transfer']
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

<a id="lesson-39-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 39.1.1 / Steps 6–7 · Model and app · Which observable result shows more learning than a count of pages visited?</strong></p>

<a id="lesson-39-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

Track progress using a reproducible result and a fresh probe rather than counting pages opened.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-39-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Track progress using a reproducible result and a fresh probe rather than counting pages opened.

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

<a id="quiz-39-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `evidence` to `['prediction', 'run', 'transfer']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-1-1.md) · [Fresh retry](practice/39-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-39-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Track progress using a reproducible result and a fresh probe rather than counting pages opened.

**Check your understanding.** Which observable result shows more learning than a count of pages visited?

**Try it.** You can run the call demo but cannot trace how 0.33 becomes 33%. Which checkpoint evidence would show progress?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-39-1-1)

**You’re ready to continue when you can show progress with a small independently checkable task** on the closing exercise and explain how you checked your answer.

**Next unit.** [39.2 · Reference Lessons](../02-reference-lessons/README.md#reference-lessons). There you will check that a reference lesson’s worked example prepares you for its practice task.

<!-- learning-navigation: start 39.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 3 of 10 in this chapter**
> 📍 Course step 560 of 579 · Current lesson 39.1.1
>
> **[Next → 39.2 Reference Lessons](../02-reference-lessons/README.md#reference-lessons)**
>
> [← Previous · 39.1 Readiness and Spaced Review](README.md#readiness-and-spaced-review)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-1-1)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/figures/39-1-1.png)

<!-- learning-navigation: end 39.1.1 bottom -->
