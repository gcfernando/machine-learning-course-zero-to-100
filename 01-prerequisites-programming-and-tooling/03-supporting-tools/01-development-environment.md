<!-- node-id: 1.3.1; role: section -->
# Record the environment that runs your code

**By the end of this unit, you can record the interpreter, folder and command needed to reproduce a Python run.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.3 Supporting Tools](README.md#move-a-record-between-representations) → 1.3.1 Development Environment

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.3.1 · Development Environment.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.3 · Supporting Tools](README.md#move-a-record-between-representations) introduces how to turn a raw row into a request that can be exchanged between programs.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Record the environment that runs your code](#lesson-1-3-1-part-1) · [2. Work it out · Record the interpreter, folder and command needed to reproduce a Python run](#lesson-1-3-1-part-2) · [3. From the saved model to the browser](#lesson-1-3-1-part-3) · [Practice and answers](#lesson-1-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 1.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 13 of 17 in this chapter**
> 📍 Course step 21 of 579 · Current lesson 1.3.1
>
> **[Next → 1.3.2 Use Git status to identify changed and untracked files](02-version-control.md#inspect-a-saved-revision)**
>
> [← Previous · 1.3 Explain a data boundary with a concrete record](README.md#move-a-record-between-representations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-3-1)

<!-- learning-navigation: end 1.3.1 top -->

</details>

<a id="lesson-1-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 1.3.1 / Steps 1–3 · Record the environment that runs your code</strong></p>

<a id="lesson-1-3-1-step-1"></a>

## 1. Introduction: build intuition

Your classmate runs the right program and gets a missing-import error. You both have Python, but perhaps you are using different interpreters. You’ll collect enough environment information to distinguish a setup problem from a data problem.

<a id="lesson-1-3-1-step-2"></a>

## 2. What it is and why it matters

An interpreter runs Python code. A virtual environment gives a project its own interpreter entry point and installed packages. A working directory is the folder used to resolve relative paths.

<a id="lesson-1-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

Record versions and the command when reproducing a result. Use an isolated environment if projects require different packages. Changing the data to fix an import error confuses two unrelated causes.

<a id="lesson-1-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 1.3.1 / Steps 4–5 · Work it out · Record the interpreter, folder and command needed to reproduce a Python run</strong></p>

<a id="lesson-1-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Reading the first four rows should yield [1, 0, 0, 1] regardless of the path from which you start a correctly configured script. Failure to find the CSV is different from finding it and reading the wrong field. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Why can a command work in one folder and fail in another?

**Worked reasoning.** A relative filename starts at the current folder. Record that folder along with the command and Python version.

Run the setup commands in the shared project guide. In programming.py compare `platform.python_version()` and `Path.cwd()` with the instructions. The data path is anchored to the script’s project directory, so launching it from another folder can change the printed working directory without changing the CSV.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.3.1**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    print("1.3.1 runtime:", platform.python_version(), "working folder:", Path.cwd())

### Miniature worked example and further practice

How can another learner run the same saved calculation? Complete the first-run setup first. A shell accepts operating-system commands, an editor changes files, and an interpreter executes Python.

A notebook can display a result from a variable created in an earlier cell. If that cell was changed or removed, the displayed result can outlive the instructions needed to reproduce it. Move the tiny calculation into a function or saved script and restart the notebook kernel before running all cells in order. A kernel is the process holding notebook variables.

![Notebook state      input cells -> kernel -> output. Restart kernel      clears remembered variables. Saved script        explicit inputs -> repeatable output](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1.3.1.png)

Read the rows from top to bottom. The printed values are the text equivalent of the diagram. You can compare them with the output below.

## Run the calculation

Use the course folder as your working directory. Install the packages from [the chapter requirements](../requirements.txt) with `python -m pip install -r 01-prerequisites-programming-and-tooling/requirements.txt`. Save or open [the example](examples/1.3.1.py), then run

```powershell
python 01-prerequisites-programming-and-tooling/03-supporting-tools/examples/1.3.1.py
```

```python
import json
import platform
import sys
from pathlib import Path

record = {
    "python": platform.python_version(),
    "script_name": Path(sys.argv[0]).name,
    "input": [2, 4, 6],
    "total": sum([2, 4, 6]),
}
print(record["input"], record["total"])
print("interpreter identified", bool(sys.executable))
print("environment recorded", bool(record["python"]))
print(json.loads(json.dumps(record))["total"])
```

Expected output

```text
[2, 4, 6] 12
interpreter identified True
environment recorded True
12
```

`sys.executable` identifies the actual interpreter. Display it when an installed package cannot be imported. In VS Code or PyCharm select that interpreter before running. Jupyter is useful for exploration, but a scheduled job needs explicit inputs, orderly execution and error reporting. In PowerShell, `Get-Location` shows your folder, `Get-ChildItem` lists files and `Set-Location` changes folders. On a Unix shell the corresponding commands are pwd, ls and cd. Quotes protect a path containing spaces. SSH connects a shell to another machine using an account and host supplied by its owner. A remote shell has its own files and interpreter. Never infer that a local package is installed remotely. Run `python -m ruff check` with a script path for lint findings and `python -m black --check` with the path to check formatting after installing those optional tools. Review the suggested edits and rerun the program. A linter checks selected rules; its success does not establish a correct calculation.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.3.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>[2, 4, 6] 12</code> |
| Terminal · final line | <code>12</code> |

</details>

<a id="lesson-1-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 1.3.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Version differences can affect numerical fitting. The project rechecks the fresh fit against the approved model using declared numeric tolerances. An import or digest failure needs investigation before interpreting a model score. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Launch Uvicorn using the same interpreter as the requirements installation. If the server cannot start, the form cannot obtain predictions. Once ready, send 1/email and check the response’s model version as well as the displayed 33.0%. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Run the setup commands in the shared project guide.

**Check your understanding.** Can the working directory change while the source CSV stays the same?

**Try it.** Write down the interpreter version, current folder and complete training command you would give someone reproducing this lesson.

[Check the shared-project answers](../shared-project-answers.md#answer-1-3-1)

<a id="quiz-1-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change the three counts to [1,3,8]. Predict the output, run the script, and record the actual interpreter path on your machine. Attempt this before opening the worked answer.

<details><summary><strong>Optional hint</strong></summary>

Change the input data first. Trace the expression one step at a time, then compare your prediction with the program.
</details>

[Worked answer](solutions/1.3.1.md) · [Fresh retry](practice/1.3.1.md)

You are ready when your changed program runs and you can explain its result. If it differs, revisit the hand calculation, fix one cause and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md)

[Chapter completion sources](../completion-sources.md)

**You’re ready to continue when you can record the interpreter, folder and command needed to reproduce a Python run** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.3.2 · Version Control and Collaboration](02-version-control.md#inspect-a-saved-revision). There you will identify which project artifact changed between two runs.

<!-- learning-navigation: start 1.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 13 of 17 in this chapter**
> 📍 Course step 21 of 579 · Current lesson 1.3.1
>
> **[Next → 1.3.2 Use Git status to identify changed and untracked files](02-version-control.md#inspect-a-saved-revision)**
>
> [← Previous · 1.3 Explain a data boundary with a concrete record](README.md#move-a-record-between-representations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-3-1)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1.3.1.png)

<!-- learning-navigation: end 1.3.1 bottom -->
