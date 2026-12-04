<!-- node-id: 32.1; role: topic -->
# Find a saved program
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [32 Getting Started From Zero](../README.md#getting-started-from-zero) → 32.1 Files, Folders and the Working Directory

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 32.1.1 | Section | [Open and save a course project](01-open-and-save.md#open-and-save-a-course-project) |

<!-- unit-reading-map -->

**In this unit**

[1. Find a saved program](#lesson-32-1-part-1) · [2. Find a saved program](#lesson-32-1-part-2) · [3. What is the difference between the program file and the model artifact?](#lesson-32-1-part-3) · [Practice and answers](#lesson-32-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 32.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 2 of 10 in this chapter**
> 📍 Course step 495 of 579 · Current lesson 32.1
>
> **[Next → 32.1.1 Open and save a course project](01-open-and-save.md#open-and-save-a-course-project)**
>
> [← Previous · 32 Getting started from zero](../README.md#getting-started-from-zero)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-1)

<!-- learning-navigation: end 32.1 top -->

</details>

<a id="lesson-32-1-part-1"></a>

<p class="lesson-band"><strong>Topic 32.1 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-32-1-step-1"></a>

## 1. Introduction: build intuition

Can you locate the program before running it?

Find the program and the frozen model as separate files.

<a id="lesson-32-1-step-2"></a>

## 2. What it is and why it matters

A file holds saved text and a folder groups files. The path examples/hello.py tells you to open examples, then hello.py. This skill lets a teammate repeat your work.

[🖥️ Follow one command through the shell, operating system, storage and Python interpreter](../computer-and-operating-system.md).

**In the shared project.** A file stores information under a name. A folder groups files. A Python interpreter reads and executes a Python program. A terminal is where you type a command to start it.

<a id="lesson-32-1-step-3"></a>

## 3. When and where to use it

Locate a program relative to the course root before interpreting a file-not-found message.

<a id="lesson-32-1-part-2"></a>

<p class="lesson-band"><strong>Topic 32.1 / Steps 4–5 · Find a saved program</strong></p>

<a id="lesson-32-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Locate examples/hello.py: examples is the folder and hello.py is the file; the program prints that path.](../../assets/figures/32-getting-started-from-zero/figures/32-1.png)

The course folder contains examples, and examples contains hello.py. Follow the named folders from top to bottom.

<a id="lesson-32-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 32.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>examples/hello.py</code> |

**Run the miniature calculation.**

```python
print("examples/hello.py")
```

print displays the text between quotation marks. Parentheses enclose that text. The slash separates the folder name and file name. If this command is saved as examples/topic-32.1.py, run python examples/topic-32.1.py from the course folder. If Python cannot find it, compare the spelling and your current folder.

Expected output

```text
examples/hello.py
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

<a id="lesson-32-1-part-3"></a>

<p class="lesson-band"><strong>Topic 32.1 / Steps 6–7 · What is the difference between the program file and the model artifact?</strong></p>

<a id="lesson-32-1-step-6"></a>

## 6. Show how to apply the concept to a model

Find the program and the frozen model as separate files. The program tells the computer what to do with the saved numbers.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-32-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The program tells the computer what to do with the saved numbers.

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

<a id="quiz-32-1"></a>

## Practical quiz 32.1

> [!TIP]
> A colleague puts the program in practice/greeting.py. Change the printed path, run it and explain which part names the folder and which names the file. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Change one input and check the saved file before rerunning.
</details>

[Worked answer](solutions/32-1.md) · [Fresh retry](practice/32-1.md)

You are ready when your output agrees and you can explain it. Otherwise revisit the example and attempt the fresh retry before opening its answer.

[Begin the section](01-open-and-save.md)

<a id="lesson-32-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Find the program and the frozen model as separate files. The program tells the computer what to do with the saved numbers.

**Check your understanding.** What is the difference between the program file and the model artifact?

**Try it.** Two files are named README.md. What makes a reference to the starter program unambiguous?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-32-1)

**Continue.** [32.1.1 · Open and save a course project](01-open-and-save.md#open-and-save-a-course-project). Open the course directory and locate the CSV and its field names before running any training command.

<!-- learning-navigation: start 32.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 2 of 10 in this chapter**
> 📍 Course step 495 of 579 · Current lesson 32.1
>
> **[Next → 32.1.1 Open and save a course project](01-open-and-save.md#open-and-save-a-course-project)**
>
> [← Previous · 32 Getting started from zero](../README.md#getting-started-from-zero)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-1)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/figures/32-1.png)

<!-- learning-navigation: end 32.1 bottom -->
