# 🖥️ What happens when you run a saved program?

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** Which file will the interpreter find from your current folder? Use [the data in lesson 32.1](01-files-and-folders/README.md#lesson-32-1-step-4) and [its worked reasoning](01-files-and-folders/README.md#lesson-32-1-step-5) to make a prediction. After the lab, [trace the application response](01-files-and-folders/README.md#lesson-32-1-step-7) and [try the lesson exercise](01-files-and-folders/README.md#lesson-32-1-practice).

<!-- reader-cue: guide -->

> [!NOTE]
> 🟦 📌 **Reading guide.** Use the headings to locate the task, follow the linked files, and check the stated prerequisites before running an example.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

A computer has a processor that carries out instructions, working memory for programs in use and storage for files that must survive a restart. The **operating system** manages these resources. Windows and Linux are two operating systems. Both let you run the same small Python program.

| What you use | What it does in this exercise |
|---|---|
| File Explorer or a Linux file manager | Shows the file on storage. A folder groups files under a name. |
| Text editor | Lets you create or change the file. Saving puts the changed text on storage. |
| Terminal and shell | The terminal displays a text session. Its shell reads your command and asks the operating system to start Python. |
| Python interpreter | Opens the file, follows its instructions and sends its output to the terminal. |
| Working directory | The starting folder for a relative path such as `examples/hello.py`. |

## Follow one command

Open a terminal in the folder containing the course README. Use the command for your system.

| Windows | Linux |
|---|---|
| `py -3 examples/hello.py` | `python3 examples/hello.py` |

Both should display **I can run Python**. The first part identifies the interpreter. The second part is a path the operating system resolves from the working directory. Running the program loads instructions into memory. The saved program still exists on storage after the process ends.

**Exercise.** Change the path to `examples/helloo.py`. Predict what fails. Restore the original name and run again.

**Worked solution.** The shell can start Python, but Python cannot open the misspelled file. Correcting the path restores the expected output. If the shell itself reports that the interpreter is unknown, the failure happened earlier. Use the [setup lesson](02-python-setup/README.md) to check interpreter installation and selection.

**Fresh retry.** Suppose a colleague saved the right file in another folder. Does restarting the computer make `examples/hello.py` resolve from your current folder? Explain before trying. **Answer.** A restart does not move the saved file. Change the working directory or supply the correct path.

[See the actual file](../examples/hello.py) · [Files and folders](01-files-and-folders/README.md)


## Connection to the shared call project

Locate the course folder, then ask your Python interpreter to list the shared experiments. A successful command confirms that the program and its imports can be found before you open the browser.

From the course folder, run `python projects/pre-call/course_cases.py schema`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
