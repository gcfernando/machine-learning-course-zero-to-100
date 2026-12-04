<!-- node-id: 32.2; role: topic -->
# Check that your interpreter runs

**By the end of this unit, you can identify the Python interpreter that will run a saved program.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [32 Getting Started From Zero](../README.md#getting-started-from-zero) → 32.2 Python and Editor Setup

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 32.2.1 | Section | [Verify the interpreter and run a script](01-verify-and-run.md#verify-the-interpreter-and-run-a-script) |

**Build on the parent lesson.** [32 · Getting Started From Zero](../README.md#getting-started-from-zero) introduces how to run a supplied prediction and explain what the displayed number means.

**Before you start.** A file holds saved information. Its path identifies its folder and name. An editor changes text, and a terminal is a window for typing commands.

<!-- unit-reading-map -->

**In this unit**

[1. Check that your interpreter runs](#lesson-32-2-part-1) · [2. Work it out · Identify the Python interpreter that will run a saved program](#lesson-32-2-part-2) · [3. Model and app · What simple test would show that an interpreter is running the intended project?](#lesson-32-2-part-3) · [Practice and answers](#lesson-32-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 32.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 4 of 10 in this chapter**
> 📍 Course step 497 of 579 · Current lesson 32.2
>
> **[Next → 32.2.1 Verify the interpreter and run a script](01-verify-and-run.md#verify-the-interpreter-and-run-a-script)**
>
> [← Previous · 32.1.1 Open and save a course project](../01-files-and-folders/01-open-and-save.md#open-and-save-a-course-project)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-2)

<!-- learning-navigation: end 32.2 top -->

</details>

<a id="lesson-32-2-part-1"></a>

<p class="lesson-band"><strong>Topic 32.2 / Steps 1–3 · Check that your interpreter runs</strong></p>

<a id="lesson-32-2-step-1"></a>

## 1. Introduction: build intuition

What evidence shows that Python executed a saved file?

First run a tiny saved program, then list the call-table experiments using the same interpreter.

<a id="lesson-32-2-step-2"></a>

## 2. What it is and why it matters

Start after finding examples/hello.py. You will run a tiny greeting before adding any packages. This gives you a quick setup check for later projects.

**In the shared project.** A file stores information under a name. A folder groups files. A Python interpreter reads and executes a Python program. A terminal is where you type a command to start it.

<a id="lesson-32-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a visible result that you can reproduce. Study the application internals later when you need to explain where its score comes from.

Check the interpreter when starting on a new computer or switching environments.

<a id="lesson-32-2-part-2"></a>

<p class="lesson-band"><strong>Topic 32.2 / Steps 4–5 · Work it out · Identify the Python interpreter that will run a saved program</strong></p>

<a id="lesson-32-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Run python examples/topic-32.2.py from the course folder to display Python ran this file.](../../assets/figures/32-getting-started-from-zero/figures/32-2.png)

The command points to the same saved hello.py file that appears inside examples. Read the file path first.

<a id="lesson-32-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An editor saves text. Use this case to identify the Python interpreter that will run a saved program.

**Worked reasoning.** An interpreter runs it. Check the interpreter command and version in the same terminal where you will run the lesson.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 32.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>Python ran this file</code> |

</details>

**Run the miniature calculation.**

```python
print("Python ran this file")
```

The print call displays the quoted text when the interpreter reads this line. Save it as examples/topic-32.2.py and run python examples/topic-32.2.py from the course folder. The words appear on the screen. If you see a missing-file error, check the folder and file spelling. The next section creates a separate environment and checks the interpreter version.

Expected output

```text
Python ran this file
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

<a id="lesson-32-2-part-3"></a>

<p class="lesson-band"><strong>Topic 32.2 / Steps 6–7 · Model and app · What simple test would show that an interpreter is running the intended project?</strong></p>

<a id="lesson-32-2-step-6"></a>

## 6. Show how to apply the concept to a model

Python is the program that runs the lesson’s instructions. A different installation can have different libraries, even when both commands are called Python.

<details markdown="1"><summary>How the saved training procedure works</summary>

First run a tiny saved program, then list the call-table experiments using the same interpreter.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

</details>

<a id="lesson-32-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

On the form, choose email and one earlier contact. The browser sends those fields. The server checks them, applies the saved preparation, scores the call and returns a probability. The browser displays 33.0%.

<details markdown="1"><summary>Inspect the request, response and backend files</summary>

First run a tiny saved program, then list the call-table experiments using the same interpreter.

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

</details>

<a id="quiz-32-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz 32.2

> [!TIP]
> Save a greeting that displays I opened my course. Run it from the terminal and report the command and output. Explain what you would check if Python reported that the file could not be opened. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Change one input and check the saved file before rerunning.
</details>

[Worked answer](solutions/32-2.md) · [Fresh retry](practice/32-2.md)

You are ready when your output agrees and you can explain it. Otherwise revisit the example and attempt the fresh retry before opening its answer.

[Begin the section](01-verify-and-run.md)

<a id="lesson-32-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** First run a tiny saved program, then list the call-table experiments using the same interpreter.

**Check your understanding.** What simple test would show that an interpreter is running the intended project?

**Try it.** Why check the Python executable before investigating an import error in a lesson?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-32-2)

**You’re ready to continue when you can identify the Python interpreter that will run a saved program** on the closing exercise and explain how you checked your answer.

**Next unit.** [32.2.1 · Verify the Interpreter and Run a Script](01-verify-and-run.md#verify-the-interpreter-and-run-a-script). There you will run a saved Python script and distinguish a path error from a missing interpreter.

<!-- learning-navigation: start 32.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 4 of 10 in this chapter**
> 📍 Course step 497 of 579 · Current lesson 32.2
>
> **[Next → 32.2.1 Verify the interpreter and run a script](01-verify-and-run.md#verify-the-interpreter-and-run-a-script)**
>
> [← Previous · 32.1.1 Open and save a course project](../01-files-and-folders/01-open-and-save.md#open-and-save-a-course-project)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-2)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/figures/32-2.png)

<!-- learning-navigation: end 32.2 bottom -->
