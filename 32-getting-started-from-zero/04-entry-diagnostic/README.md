<!-- node-id: 32.4; role: topic -->
# Plan a useful second attempt

**By the end of this unit, you can identify the first step of a prediction you cannot yet explain.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [32 Getting Started From Zero](../README.md#getting-started-from-zero) → 32.4 Entry Diagnostics and Study Planning

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 32.4.1 | Section | [Choose a starting lesson](01-choose-a-starting-lesson.md#choose-a-starting-lesson) |

**Build on the parent lesson.** [32 · Getting Started From Zero](../README.md#getting-started-from-zero) introduces how to run a supplied prediction and explain what the displayed number means.

**Before you start.** A file holds saved information. Its path identifies its folder and name. An editor changes text, and a terminal is a window for typing commands.

<!-- unit-reading-map -->

**In this unit**

[1. Plan a useful second attempt](#lesson-32-4-part-1) · [2. Work it out · Identify the first step of a prediction you cannot yet explain](#lesson-32-4-part-2) · [3. Model and app · Why change only one form input during a retry?](#lesson-32-4-part-3) · [Practice and answers](#lesson-32-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 32.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 9 of 10 in this chapter**
> 📍 Course step 502 of 579 · Current lesson 32.4
>
> **[Next → 32.4.1 Choose a starting lesson](01-choose-a-starting-lesson.md#choose-a-starting-lesson)**
>
> [← Previous · 32.3.2 Learn a rule from examples](../03-first-prediction/02-learn-a-rule.md#learn-a-rule-from-examples)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-4)

<!-- learning-navigation: end 32.4 top -->

</details>

<a id="lesson-32-4-part-1"></a>

<p class="lesson-band"><strong>Topic 32.4 / Steps 1–3 · Plan a useful second attempt</strong></p>

<a id="lesson-32-4-step-1"></a>

## 1. Introduction: build intuition

Can you read 0.3 as 30% but cannot explain why the action is contact?

Change one input at a time on a retry.

<a id="lesson-32-4-step-2"></a>

## 2. What it is and why it matters

You can start here once you can read the words on a terminal screen. After running a program, record what you actually managed to do. A learner found a file and ran it but needed help to explain its output.

**In the shared project.** A file stores information under a name. A folder groups files. A Python interpreter reads and executes a Python program. A terminal is where you type a command to start it.

<a id="lesson-32-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a visible result that you can reproduce. Study the application internals later when you need to explain where its score comes from.

Target the first step you cannot reproduce independently when planning a second attempt.

<a id="lesson-32-4-part-2"></a>

<p class="lesson-band"><strong>Topic 32.4 / Steps 4–5 · Work it out · Identify the first step of a prediction you cannot yet explain</strong></p>

<a id="lesson-32-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

**Miniature example.**

![Finding and running succeeded. Explaining the output needs another attempt.](../../assets/figures/32-getting-started-from-zero/04-entry-diagnostic/attempt.png)

Read the three rows from the top. Two tasks are complete. One still needs practice. From the course folder enter `python` to open the interpreter. Type these lines, pressing Enter after each. At the end type `exit()` and press Enter to leave.

<a id="lesson-32-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Can you read 0.3 as 30% but cannot explain why the action is contact?

**Worked reasoning.** Trace the comparison with the cutoff before revisiting how files are saved.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 32.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>finished</code> | <code>2</code> |
| Line 2 · <code>remaining</code> | <code>1</code> |
| Terminal · final line | <code>1</code> |

</details>

**Run the miniature calculation.**

```python
finished = 2
remaining = 3 - finished
print(remaining)
```

Expected output

```text
1
```

The minus sign takes away the two finished tasks from three total tasks. Python displays 1. Change 2 to 1 and run all three lines again. Now two tasks remain. A name error means Python has yet to see that name spelled the same way.

<details markdown="1"><summary>Shared project comparison · missing</summary>

**Hand check on the call records.** Count the known training inputs: 96 − 8 = 88. Sort those 88 and average the two middle entries, both 3. Replace an unknown count with that saved 3. Preserve a recorded zero as zero.

From the course folder run `python projects/pre-call/course_cases.py missing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (missing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `stored_replacement` = `3.0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from statistics import median
    known = [r["prior_contacts"] for r in train if r["prior_contacts"] is not None]
    print(len(known), median(known))

</details>

<a id="lesson-32-4-part-3"></a>

<p class="lesson-band"><strong>Topic 32.4 / Steps 6–7 · Model and app · Why change only one form input during a retry?</strong></p>

<a id="lesson-32-4-step-6"></a>

## 6. Show how to apply the concept to a model

If you can follow the score but lose the decision, repeat the cutoff comparison first. The model can keep the same parameters during this check.

<details markdown="1"><summary>How the saved training procedure works</summary>

Change one input at a time on a retry. A blank phone count and zero contacts make a revealing first pair of probes.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

</details>

<a id="lesson-32-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

On the form, choose phone and a blank count. The browser sends those fields. The server checks them, applies the saved preparation, scores the call and returns a probability. The browser displays 29.5%.

<details markdown="1"><summary>Inspect the request, response and backend files</summary>

A blank phone count and zero contacts make a revealing first pair of probes.

Leave the count empty in the form. It becomes JSON null and the backend substitutes the frozen training median. Typing zero deliberately tests a different request.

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

</details>

<a id="quiz-32-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Of four tasks you could find a file, run it and read the printed number. You needed help explaining that number. Change the example and write down which task you will retry tomorrow. Try first.

<details><summary><strong>Hint</strong></summary>

Count the tasks you did without help.
</details>

<details><summary><strong>Worked answer</strong></summary>

Set finished to 3 and subtract it from 4. Python displays 1. Schedule explaining the number using a fresh input. Reading a number aloud alone does not establish what it measures.
</details>

<a id="retry"></a>

**Ready?** If your plan identifies a specific action, take the diagnostic below. Otherwise look again at the three rows in the diagram. Retry with five tasks of which you completed two.

<details><summary><strong>Retry answer</strong></summary>

Five minus two leaves three. List one of those three actions and choose a date to try it again.
</details>

[Take the diagnostic](01-choose-a-starting-lesson.md) · [Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-32-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Change one input at a time on a retry. A blank phone count and zero contacts make a revealing first pair of probes.

**Check your understanding.** Why change only one form input during a retry?

**Try it.** You can reproduce the displayed probability but cannot explain why the action is contact. Which part should your second attempt isolate?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-32-4)

**You’re ready to continue when you can identify the first step of a prediction you cannot yet explain** on the closing exercise and explain how you checked your answer.

**Next unit.** [32.4.1 · Choose a Starting Lesson](01-choose-a-starting-lesson.md#choose-a-starting-lesson). There you will choose the next prerequisite from an observable difficulty.

<!-- learning-navigation: start 32.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 9 of 10 in this chapter**
> 📍 Course step 502 of 579 · Current lesson 32.4
>
> **[Next → 32.4.1 Choose a starting lesson](01-choose-a-starting-lesson.md#choose-a-starting-lesson)**
>
> [← Previous · 32.3.2 Learn a rule from examples](../03-first-prediction/02-learn-a-rule.md#learn-a-rule-from-examples)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-4)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/04-entry-diagnostic/attempt.png)

<!-- learning-navigation: end 32.4 bottom -->
