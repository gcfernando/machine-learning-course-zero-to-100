<!-- node-id: 32.4.1; role: section -->
# Choose a starting lesson
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [32 Getting Started From Zero](../README.md#getting-started-from-zero) → [32.4 Entry Diagnostics and Study Planning](README.md#plan-a-useful-second-attempt) → 32.4.1 Choose a Starting Lesson

<!-- unit-reading-map -->

**In this unit**

[1. Choose a starting lesson](#lesson-32-4-1-part-1) · [2. Choose a starting lesson](#lesson-32-4-1-part-2) · [3. How would you choose which starter lesson to revisit after an error?](#lesson-32-4-1-part-3) · [Practice and answers](#lesson-32-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 32.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 10 of 10 in this chapter**
> 📍 Course step 503 of 579 · Current lesson 32.4.1
>
> **[Next → 33 A bridge into mathematics](../../33-math-bridge/README.md#a-bridge-into-mathematics)**
>
> [← Previous · 32.4 Plan a useful second attempt](README.md#plan-a-useful-second-attempt)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-4-1)

<!-- learning-navigation: end 32.4.1 top -->

</details>

<a id="lesson-32-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 32.4.1 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-32-4-1-step-1"></a>

## 1. Introduction: build intuition

Can you use a file, read a picture and explain a number?

Use the first failed step to choose where to restart: a file path, an input type, a prediction or its interpretation. In the worked program, start with <code>total</code> at <code>8</code>. Follow that value to the result in step 5.

<a id="lesson-32-4-1-step-2"></a>

## 2. What it is and why it matters

Take five minutes for reading, five for typing and ten for the exercise. The calculation itself finishes almost immediately. New learners may begin directly with [files and folders](../01-files-and-folders/README.md).

**In the shared project.** A file stores information under a name. A folder groups files. A Python interpreter reads and executes a Python program. A terminal is where you type a command to start it.

<a id="lesson-32-4-1-step-3"></a>

## 3. When and where to use it

Choose the starter lesson corresponding to the actual failure: locating, running or interpreting a program.

<a id="lesson-32-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 32.4.1 / Steps 4–5 · Choose a starting lesson</strong></p>

<a id="lesson-32-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Box A took three minutes. Box B took five minutes. Each square represents one minute.](../../assets/figures/32-getting-started-from-zero/04-entry-diagnostic/boxes.png)

Start with Box A. Count its three squares. Count five for B. To share the eight minutes equally, move one minute from B to A. Each now has four. That equal share is their mean packing time.

<a id="lesson-32-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 32.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>total</code> | <code>8</code> |
| Terminal · final line | <code>4.0</code> |

**Run the miniature calculation.**

```python
total = 3 + 5
print(total)
print(total / 2)
```

Expected output

```text
8
4.0
```

Save those lines as `packing.py` in the course folder and run `python packing.py` there. The first output is 8 minutes in all. The second is 4.0 minutes per box. The slash divides the total into two equal shares. If Python cannot find the file, check the spelling and current folder. Change 5 to 7 to get 10 and 5.0.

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

<a id="lesson-32-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 32.4.1 / Steps 6–7 · How would you choose which starter lesson to revisit after an error?</strong></p>

<a id="lesson-32-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

Use the first failed step to choose where to restart: a file path, an input type, a prediction or its interpretation.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-32-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use the first failed step to choose where to restart: a file path, an input type, a prediction or its interpretation.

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

<a id="quiz-32-4-1"></a>

## Practical quiz

> [!TIP]
> Box C took two minutes and D took six. Without opening the answer, (1) find your saved script in the terminal, (2) change it and run it, (3) draw a square for each minute in two labeled rows, (4) report the total with its unit and (5) explain the mean using the marks. Give yourself 2 points per independent action, 1 with a hint and 0 if blocked. Record the first action that needed help in the [progress log](progress.csv).

<details><summary><strong>Hint</strong></summary>

Check your folder before changing code. Share the total equally between the two boxes.
</details>

<details><summary><strong>Worked answer and placement</strong></summary>

Use `dir` in PowerShell to find packing.py, change the sum to 2 + 6, save and run. The two rows contain two and six squares. The total is 8 minutes. Move two squares from D to C to see why each would have four at the mean. If action 1 needed help, revisit [files](../01-files-and-folders/01-open-and-save.md). For action 2, revisit [run a script](../02-python-setup/01-verify-and-run.md). For actions 3–5 revisit [counts](../../33-math-bridge/01-arithmetic/README.md) and [time units](../../33-math-bridge/01-arithmetic/01-compare-units.md).
</details>

<a id="retry"></a>

**Ready?** Repeat the task tomorrow with times of one and seven minutes. Make the drawing before opening the answer. Move forward when you can do each action independently.

<details><summary><strong>Retry answer</strong></summary>

The rows contain one and seven squares. The program prints 8 and 4.0. Transfer three squares from the longer row to explain the four-minute mean.
</details>

[First prediction](../03-first-prediction/01-threshold-rule.md) · [Parent](README.md) · [Home](../../README.md)

<a id="lesson-32-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use the first failed step to choose where to restart: a file path, an input type, a prediction or its interpretation.

**Check your understanding.** How would you choose which starter lesson to revisit after an error?

**Try it.** A learner can find and execute the script but mistakes 0.33 for 0.33%. What should they practice next?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-32-4-1)

**Continue.** [33 · A bridge into mathematics](../../33-math-bridge/README.md#a-bridge-into-mathematics). Use the next lesson to carry the project into a new setting.

<!-- learning-navigation: start 32.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 10 of 10 in this chapter**
> 📍 Course step 503 of 579 · Current lesson 32.4.1
>
> **[Next → 33 A bridge into mathematics](../../33-math-bridge/README.md#a-bridge-into-mathematics)**
>
> [← Previous · 32.4 Plan a useful second attempt](README.md#plan-a-useful-second-attempt)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-4-1)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/04-entry-diagnostic/boxes.png)

<!-- learning-navigation: end 32.4.1 bottom -->
