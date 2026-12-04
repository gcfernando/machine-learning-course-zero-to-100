<!-- node-id: 1.3.1; role: section -->
# Record the environment that runs your code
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

<a id="quiz-1-3-1"></a>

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
