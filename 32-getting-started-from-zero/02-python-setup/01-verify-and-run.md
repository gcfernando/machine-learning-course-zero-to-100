<!-- node-id: 32.2.1; role: section -->
# Verify the interpreter and run a script

**By the end of this unit, you can run a saved Python script and distinguish a path error from a missing interpreter.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [32 Getting Started From Zero](../README.md#getting-started-from-zero) → [32.2 Python and Editor Setup](README.md#check-that-your-interpreter-runs) → 32.2.1 Verify the Interpreter and Run a Script

**Build on the parent lesson.** [32.2 · Python and Editor Setup](README.md#check-that-your-interpreter-runs) introduces how to identify the Python interpreter that will run a saved program.

**Before you start.** A file holds saved information. Its path identifies its folder and name. An editor changes text, and a terminal is a window for typing commands.

<!-- unit-reading-map -->

**In this unit**

[1. Verify the interpreter and run a script](#lesson-32-2-1-part-1) · [2. Work it out · Run a saved Python script and distinguish a path error from a missing interpreter](#lesson-32-2-1-part-2) · [3. Model and app · What should you verify when a saved script runs but reports a missing package?](#lesson-32-2-1-part-3) · [Practice and answers](#lesson-32-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 32.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 5 of 10 in this chapter**
> 📍 Course step 498 of 579 · Current lesson 32.2.1
>
> **[Next → 32.3 Choose an action from an item count](../03-first-prediction/README.md#choose-an-action-from-an-item-count)**
>
> [← Previous · 32.2 Check that your interpreter runs](README.md#check-that-your-interpreter-runs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-2-1)

<!-- learning-navigation: end 32.2.1 top -->

</details>

<a id="lesson-32-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 32.2.1 / Steps 1–3 · Verify the interpreter and run a script</strong></p>

<a id="lesson-32-2-1-step-1"></a>

## 1. Introduction: build intuition

How can you tell which Python runs your file?

A correct interpreter needs the project's installed libraries.

<a id="lesson-32-2-1-step-2"></a>

## 2. What it is and why it matters

Begin after locating `examples/hello.py`. The interpreter is the program that reads Python instructions. Its version identifies a release. This helps reproduce a project.

Open a terminal in the extracted course folder. On Windows, open that folder in File Explorer, type `powershell` in its address bar and press Enter. On Linux open Terminal and type `cd ` followed by the folder path, enclosed in double quotes if it contains spaces. `cd` changes the current folder. Use `Get-Location` and `Get-ChildItem` in PowerShell, or `pwd` and `ls` on Linux, to check that README.md and examples are present.

Use Python 3.12 for the tested course setup. If `python --version` fails on Windows, install Python 3.12 from python.org and reopen PowerShell. On Linux first try `python3 --version` and use `python3` for the setup commands if it reports Python 3.12. The [Windows and Ubuntu setup review](../../docs/setup-release-review.md) records the exact tested interpreters, virtual environments, successful commands and recovery cases.

**In the shared project.** A file stores information under a name. A folder groups files. A Python interpreter reads and executes a Python program. A terminal is where you type a command to start it.

<a id="lesson-32-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a visible result that you can reproduce. Study the application internals later when you need to explain where its score comes from.

Separate a missing executable, a wrong script path and a missing package when a first run fails.

<a id="lesson-32-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 32.2.1 / Steps 4–5 · Work it out · Run a saved Python script and distinguish a path error from a missing interpreter</strong></p>

<a id="lesson-32-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![The environment interpreter runs examples/hello.py and prints I can run Python. A misspelled helloo.py path fails and must be corrected.](../../assets/figures/32-getting-started-from-zero/figures/32-2-1.png)

Read the path in the middle first. Use exactly the same file path in the command. From the course folder run the following terminal commands.

<a id="lesson-32-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If Python reports it cannot open a named file, the interpreter has started. Use this case to run a saved Python script and distinguish a path error from a missing interpreter.

**Worked reasoning.** Check the current folder and the exact filename before reinstalling anything.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 32.2.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>I can run Python</code> |

</details>

**Run the miniature calculation.**

```text
python --version
python -m venv .venv
```

On Windows run `.\.venv\Scripts\python.exe examples/hello.py`. On macOS/Linux use `./.venv/bin/python examples/hello.py`. If your system uses `python3`, use that command for the two setup commands. A virtual environment is a folder containing a separate interpreter and its packages. Directly invoking that interpreter works without activation. Later package installation uses that same interpreter followed by `-m pip install` and the named package.

The saved Python example is self-contained.

```python
print("I can run Python")
```

Expected output

```text
I can run Python
```

Expected output is `I can run Python`. Open `examples/hello.py` in your editor and choose the interpreter inside `.venv` for editor run buttons. A notebook has a kernel, the interpreter that executes its cells. Select this same interpreter when you later use notebooks.

Try `python examples/helloo.py`. A missing-file error means Python started but could not find the named file. Inspect the spelling and your current folder, then recover with `python examples/hello.py`. If you see `>>>`, leave Python using `exit()` and retry in the terminal.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-32-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 32.2.1 / Steps 6–7 · Model and app · What should you verify when a saved script runs but reports a missing package?</strong></p>

<a id="lesson-32-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Running the small script checks the interpreter and path. A successful greeting is enough for this step; the full model has additional package requirements.

<details markdown="1"><summary>How the saved training procedure works</summary>

A correct interpreter needs the project's installed libraries. Verify its version and path before diagnosing a model-loading problem.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

</details>

<a id="lesson-32-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

On the form, choose phone and a blank count. The browser sends those fields. The server checks them, applies the saved preparation, scores the call and returns a probability. The browser displays 29.5%.

<details markdown="1"><summary>Inspect the request, response and backend files</summary>

Verify its version and path before diagnosing a model-loading problem.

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

</details>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz 32.2.1

<a id="quiz-32-2-1"></a>
Change the saved greeting to print("My first run"), run it through the environment interpreter, and repair a misspelled filename command. Record the version and successful output. Attempt this before opening the answer. Produce the requested result and explain how you got it.

<details><summary><strong>Optional hint</strong></summary>

Use the interpreter path inside .venv.
</details>

[Worked answer](solutions/32-2-1.md) · [Fresh retry](practice/32-2-1.md)

If your result agrees with the answer and you can explain it, continue using the next link. Otherwise reread the example and attempt the fresh retry before opening its answer.

<a id="lesson-32-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A correct interpreter needs the project's installed libraries. Verify its version and path before diagnosing a model-loading problem.

**Check your understanding.** What should you verify when a saved script runs but reports a missing package?

**Try it.** The terminal says it cannot open the lesson script. Does that establish that Python itself is missing?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-32-2-1)

**You’re ready to continue when you can run a saved Python script and distinguish a path error from a missing interpreter** on the closing exercise and explain how you checked your answer.

**Next unit.** [32.3 · First Prediction Exercise](../03-first-prediction/README.md#choose-an-action-from-an-item-count). There you will apply one simple decision rule to a value on either side of its boundary.

<!-- learning-navigation: start 32.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 5 of 10 in this chapter**
> 📍 Course step 498 of 579 · Current lesson 32.2.1
>
> **[Next → 32.3 Choose an action from an item count](../03-first-prediction/README.md#choose-an-action-from-an-item-count)**
>
> [← Previous · 32.2 Check that your interpreter runs](README.md#check-that-your-interpreter-runs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-2-1)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/figures/32-2-1.png)

<!-- learning-navigation: end 32.2.1 bottom -->
