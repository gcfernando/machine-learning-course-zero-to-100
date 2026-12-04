<!-- node-id: 32.1.1; role: section -->
# Open and save a course project

**By the end of this unit, you can save hello.py, find it again and explain what its one line prints.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [32 Getting Started From Zero](../README.md#getting-started-from-zero) → [32.1 Files, Folders and the Working Directory](README.md#find-a-saved-program) → 32.1.1 Open and Save a Course Project

**Build on the parent lesson.** [32.1 · Files, Folders and the Working Directory](README.md#find-a-saved-program) introduces how to identify a saved program by its folder and filename.

**Before you start.** A file holds saved information. Its path identifies its folder and name. An editor changes text, and a terminal is a window for typing commands.

<!-- unit-reading-map -->

**In this unit**

[1. Find the file you saved](#lesson-32-1-1-part-1) · [2. Save hello.py and predict its output](#lesson-32-1-1-part-2) · [3. Locate the program that serves the model](#lesson-32-1-1-part-3) · [Practice and answers](#lesson-32-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 32.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 3 of 10 in this chapter**
> 📍 Course step 496 of 579 · Current lesson 32.1.1
>
> **[Next → 32.2 Check that your interpreter runs](../02-python-setup/README.md#check-that-your-interpreter-runs)**
>
> [← Previous · 32.1 Find a saved program](README.md#find-a-saved-program)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-1-1)

<!-- learning-navigation: end 32.1.1 top -->

</details>

<a id="lesson-32-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 32.1.1 / Steps 1–3 · Find the file you saved</strong></p>

<a id="lesson-32-1-1-step-1"></a>

## 1. Introduction: build intuition

You saved a greeting yesterday. Today two folders contain a file with the same name. How can you tell which copy you are about to run?

Find the examples folder and the saved file named hello.py. The path tells you which copy you are about to run.

<a id="lesson-32-1-1-step-2"></a>

## 2. What it is and why it matters

For this exercise, a file holds saved text. A folder holds files and other folders. A path tells you which folders to open. The folder and the filename together identify the copy you intend to run.

In `examples/hello.py`, `examples` names the folder and `hello.py` names the file. The ending `.py` identifies Python code. Open it in a plain text editor such as Notepad. Save as `hello.py` with the file type set to All files. Enable filename extensions in your file explorer to check the ending. A name ending in `.py.txt` needs renaming to `.py`.

**In the shared project.** The call records live in [raw.csv](../../projects/pre-call/data/raw.csv). The instructions that read those records live in [orientation.py](../../projects/pre-call/orientation.py). The names tell you which file to inspect.

<a id="lesson-32-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a visible result that you can reproduce. Study the application internals later when you need to explain where its score comes from.

Save the intended file and verify its path before debugging an apparent failure to apply an edit.

<a id="lesson-32-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 32.1.1 / Steps 4–5 · Save hello.py and predict its output</strong></p>

<a id="lesson-32-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Find call-0-01-0 in the CSV above. Its recorded outcome is 0, while the next row contains 1. Opening the data file lets you read those values. Opening the Python file lets you read the instructions that process them.

**Miniature example.**

![Save examples/hello.py with the .py extension. Its saved instruction prints I can run Python after setup.](../../assets/figures/32-getting-started-from-zero/figures/32-1-1.png)

Read the diagram from folder to file to printed message. If your message differs, compare the path in your command with the path of the file you edited.

<a id="lesson-32-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** In the examples folder, save hello.py containing the line `print("I can run Python")`. Close it. Can you find that exact file and predict its output?

**Worked reasoning.** Reopen examples/hello.py and check the extension. The quotes surround the text to display; they are not printed. After Python setup, running `python examples/hello.py` from the course root should display I can run Python.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 32.1.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>I can run Python</code> |

</details>

**Run the miniature calculation.**

```python
print("I can run Python")
```

Expected output

```text
I can run Python
```

`print` displays text. Parentheses enclose what to display. Quotation marks identify the text and do not appear in the output. Save this exact line in `examples/hello.py`. Run it after the setup page. The expected output is `I can run Python`.

A terminal is a window for commands. Its prompt, such as `PS C:\course>`, is supplied by the terminal. Type the command after it. An editor changes saved text. A Python prompt looks like `>>>` and accepts Python expressions. Type `exit()` to leave that prompt before entering terminal commands.

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-32-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 32.1.1 / Steps 6–7 · Locate the program that serves the model</strong></p>

<a id="lesson-32-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

Saving hello.py makes its instructions available for Python to run. Editing that small program does not modify the trained model. Check the filename and its printed message before moving on.

<details markdown="1"><summary>How the saved training procedure works</summary>

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Find the examples folder and the saved file named hello.py. The path tells you which copy you are about to run.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

</details>

<a id="lesson-32-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

On the form, choose email and one earlier contact. The browser sends those fields. The server checks them, applies the saved preparation, scores the call and returns a probability. The browser displays 33.0%.

<details markdown="1"><summary>Inspect the request, response and backend files</summary>

Find the examples folder and the saved file named hello.py. The path tells you which copy you are about to run.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz 32.1.1

<a id="quiz-32-1-1"></a>
Create examples/welcome.py containing print("Welcome to my course"). Explain which part of the path names the file and how you checked the extension. Attempt this before opening the answer. Produce the requested result and explain how you got it.

<details><summary><strong>Optional hint</strong></summary>

Look at the part after the slash.
</details>

[Worked answer](solutions/32-1-1.md) · [Fresh retry](practice/32-1-1.md)

If your result agrees with the answer and you can explain it, continue using the next link. Otherwise reread the example and attempt the fresh retry before opening its answer.

<a id="lesson-32-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A folder, filename and extension identify your saved instructions. The words inside print’s quotation marks are what you expect to see when you run them.

**Check your understanding.** Which part of examples/hello.py locates the folder, and which part names the program?

**Try it.** Save hello.py with a new message of your choice. Close and reopen the saved file. Write its path and the exact words you expect Python to print. If you see the old message, what will you check first?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-32-1-1)

**You’re ready to continue when you can save hello.py, find it again and explain what its one line prints** on the closing exercise and explain how you checked your answer.

**Next unit.** [32.2 · Python and Editor Setup](../02-python-setup/README.md#check-that-your-interpreter-runs). There you will identify the Python interpreter that will run a saved program.

<!-- learning-navigation: start 32.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 3 of 10 in this chapter**
> 📍 Course step 496 of 579 · Current lesson 32.1.1
>
> **[Next → 32.2 Check that your interpreter runs](../02-python-setup/README.md#check-that-your-interpreter-runs)**
>
> [← Previous · 32.1 Find a saved program](README.md#find-a-saved-program)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-1-1)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/figures/32-1-1.png)

<!-- learning-navigation: end 32.1.1 bottom -->
