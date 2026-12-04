<!-- node-id: 31.1; role: topic -->
# Beginner Projects

**By the end of this unit, you can build the smallest repeatable path from one call row to one displayed estimate.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [31 Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications) → 31.1 Beginner Projects

**Build on the parent lesson.** [31 · Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications) introduces how to assemble evidence that lets another learner repeat one complete project.

**Before you start.** A baseline is a simple reference method. A repeatable project includes the inputs, runnable steps, outputs and a defined comparison. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Beginner Projects](#lesson-31-1-part-1) · [2. Work it out · Build the smallest repeatable path from one call row to one displayed estimate](#lesson-31-1-part-2) · [3. Model and app · Which small deliverables make a first project reproducible?](#lesson-31-1-part-3) · [Practice and answers](#lesson-31-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 31.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 31 · 2 of 7 in this chapter**
> 📍 Course step 488 of 579 · Current lesson 31.1
>
> **[Next → 31.2 Intermediate Projects](../02-intermediate-projects/README.md#intermediate-projects)**
>
> [← Previous · 31 Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-31-1)

<!-- learning-navigation: end 31.1 top -->

</details>

<a id="lesson-31-1-part-1"></a>

<p class="lesson-band"><strong>Topic 31.1 / Steps 1–3 · Beginner Projects</strong></p>

<a id="lesson-31-1-step-1"></a>

## 1. Introduction: build intuition

Choose one known call, omit its future label, and score the remaining inputs with the saved model. Can a beginner project beat a simple baseline?

Start with counts, a constant baseline and one repeatable prediction.

<a id="lesson-31-1-step-2"></a>

## 2. What it is and why it matters

Predict four packing times with a constant of three minutes. Report absolute errors before building a more complicated model. Keep the final cases aside until choices are frozen and save the exact data recipe.

**In the shared project.** A project connects one decision to a dataset, a repeatable procedure, an evaluation and a usable result. Its evidence should identify the exact inputs, method and outcome someone else can check.

<a id="lesson-31-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Build the smallest project that tests your claim. Add deployment or monitoring work when the claim requires evidence about operational behavior.

Use a first project to connect one record, one prediction and one intelligible decision.

<a id="lesson-31-1-part-2"></a>

<p class="lesson-band"><strong>Topic 31.1 / Steps 4–5 · Work it out · Build the smallest repeatable path from one call row to one displayed estimate</strong></p>

<a id="lesson-31-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Two subscriptions appear among four opportunities, and the same customer contributes two rows.

**Miniature example.**

![actual = [2, 3, 4, 3] gives 0.5.](../../assets/figures/31-practical-projects-and-real-world-applications/01-beginner-projects/figures/31-1.png)

Follow the input into the calculation. Report the unit and denominator. Attach actual predictions so another reader can reproduce the score.

<a id="lesson-31-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Choose one known call, omit its future label, and score the remaining inputs with the saved model. Use this case to build the smallest repeatable path from one call row to one displayed estimate.

**Worked reasoning.** Compare the returned probability with the browser display.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 31.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>actual</code> | <code>[2, 3, 4, 3]</code> |
| Terminal · final line | <code>0.5</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 31-practical-projects-and-real-world-applications/01-beginner-projects/examples/31-1.py`. [Open the script](examples/31-1.py).

```python
actual = [2, 3, 4, 3]
print(sum(abs(v-3) for v in actual)/len(actual))
```

Expected output

```text
0.5
```

<details markdown="1"><summary>Shared project comparison · frequency</summary>

**Hand check on the call records.** Add the outcome flags: 1 + 0 + 0 + 1 = 2. Divide by four calls to get 0.5. Extending the same count to all training calls gives 28/96, about 0.292.

From the course folder run `python projects/pre-call/course_cases.py frequency`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (frequency)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `share` = `0.5`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [row["subscribed_within_7d"] for row in train[:4]]
    print(sum(flags), len(flags), sum(flags) / len(flags))

</details>

<a id="lesson-31-1-part-3"></a>

<p class="lesson-band"><strong>Topic 31.1 / Steps 6–7 · Model and app · Which small deliverables make a first project reproducible?</strong></p>

<a id="lesson-31-1-step-6"></a>

## 6. Show how to apply the concept to a model

Start with counts, a constant baseline and one repeatable prediction. Four real rows from a synthetic file are enough for a first manual check.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-31-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Four real rows from a synthetic file are enough for a first manual check.

The displayed estimate is for the entered count and channel. To show a sample proportion instead you would need to define which historical calls belong in its denominator.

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

<a id="quiz-31-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `actual` to `[3, 3, 3, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/31-1.md) · [Fresh retry](practice/31-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-31-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Start with counts, a constant baseline and one repeatable prediction. Four real rows from a synthetic file are enough for a first manual check.

**Check your understanding.** Which small deliverables make a first project reproducible?

**Try it.** Choose the smallest end-to-end demonstration for a first project using the shared calls.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-31-1)

**You’re ready to continue when you can build the smallest repeatable path from one call row to one displayed estimate** on the closing exercise and explain how you checked your answer.

**Next unit.** [31.2 · Intermediate Projects](../02-intermediate-projects/README.md#intermediate-projects). There you will extend a working predictor with a fair baseline comparison.

<!-- learning-navigation: start 31.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 31 · 2 of 7 in this chapter**
> 📍 Course step 488 of 579 · Current lesson 31.1
>
> **[Next → 31.2 Intermediate Projects](../02-intermediate-projects/README.md#intermediate-projects)**
>
> [← Previous · 31 Practical Projects and Real-World Applications](../README.md#practical-projects-and-real-world-applications)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-31-1)
> 🔎 [Open full-size figure](../../assets/figures/31-practical-projects-and-real-world-applications/01-beginner-projects/figures/31-1.png)

<!-- learning-navigation: end 31.1 bottom -->
