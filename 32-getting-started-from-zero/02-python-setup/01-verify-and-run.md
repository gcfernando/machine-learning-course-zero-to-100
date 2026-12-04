<!-- node-id: 32.2.1; role: section -->
# Verify the interpreter and run a script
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

[Course home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

How can you tell which Python runs your file? Begin after locating `examples/hello.py`. The interpreter is the program that reads Python instructions. Its version identifies a release. This helps reproduce a project.

Open a terminal in the extracted course folder. On Windows, open that folder in File Explorer, type `powershell` in its address bar and press Enter. On Linux open Terminal and type `cd ` followed by the folder path, enclosed in double quotes if it contains spaces. `cd` changes the current folder. Use `Get-Location` and `Get-ChildItem` in PowerShell, or `pwd` and `ls` on Linux, to check that README.md and examples are present.

Use Python 3.12 for the tested course setup. If `python --version` fails on Windows, install Python 3.12 from python.org and reopen PowerShell. On Linux first try `python3 --version` and use `python3` for the setup commands if it reports Python 3.12. The [Windows and Ubuntu setup review](../../docs/setup-release-review.md) records the exact tested interpreters, virtual environments, successful commands and recovery cases.

![The environment interpreter runs examples/hello.py and prints I can run Python. A misspelled helloo.py path fails and must be corrected.](../../assets/figures/32-getting-started-from-zero/figures/32-2-1.png)

Read the path in the middle first. Use exactly the same file path in the command. From the course folder run the following terminal commands.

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

## Practical quiz 32.2.1

<a id="quiz-32-2-1"></a>
Change the saved greeting to print("My first run"), run it through the environment interpreter, and repair a misspelled filename command. Record the version and successful output. Attempt this before opening the answer. Produce the requested result and explain how you got it.

<details><summary><strong>Optional hint</strong></summary>

Use the interpreter path inside .venv.
</details>

[Worked answer](solutions/32-2-1.md) · [Fresh retry](practice/32-2-1.md)

If your result agrees with the answer and you can explain it, continue using the next link. Otherwise reread the example and attempt the fresh retry before opening its answer.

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
