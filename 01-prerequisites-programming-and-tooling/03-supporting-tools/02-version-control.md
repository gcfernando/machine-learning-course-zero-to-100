<!-- node-id: 1.3.2; role: section -->
# Inspect a saved revision
<!-- learning-navigation: start 1.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 14 of 17 in this chapter**
> 📍 Course step 22 of 579 · Current lesson 1.3.2
>
> **[Next → 1.3.3 Run a grouped SQL sum and interpret its rows](03-data-access.md#ask-a-small-database-for-totals)**
>
> [← Previous · 1.3.1 Record the environment that runs your code](01-development-environment.md#record-the-environment-that-runs-your-code)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-3-2)

<!-- learning-navigation: end 1.3.2 top -->

[Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

Which files changed since a saved revision? You need file paths from Chapter 32 and the previous topic. Git records snapshots of selected files. A commit is one named snapshot with a message. The example creates a disposable repository so you can inspect a change safely.

Save count.txt containing 2 parcels and commit it. Changing that file to 3 parcels makes it modified. A new notes.txt has never entered a commit, so its status is untracked. Review both before choosing a future snapshot.

![Committed count.txt = 2 parcels; Edited count.txt = 3 parcels;  M count.txt = tracked file modified; ?? notes.txt = new file untracked.](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1-3-2.png)

Read the boxes from top to bottom. ?? notes.txt = new file untracked is the result to check. The labels above preserve the input names and units.

## Run and inspect

Use the course folder as your working directory. Save or open [examples/1-3-2.py](examples/1-3-2.py). Run `python 01-prerequisites-programming-and-tooling/03-supporting-tools/examples/1-3-2.py`.

```python
from pathlib import Path
import subprocess
import tempfile
with tempfile.TemporaryDirectory() as work:
    def git(*args):
        return subprocess.check_output(["git", "-C", work, *args], text=True)
    git("init", "--quiet")
    path = Path(work) / "count.txt"
    path.write_text("2 parcels", encoding="utf-8")
    git("add", "count.txt")
    git("-c", "user.name=Course Demo", "-c", "user.email=demo@example.invalid", "commit", "--quiet", "-m", "Save parcel count")
    path.write_text("3 parcels", encoding="utf-8")
    (Path(work) / "notes.txt").write_text("Check the source", encoding="utf-8")
    print(git("status", "--short"), end="")
```

The expected terminal output is

```text
 M count.txt
?? notes.txt
```

subprocess starts Git as a separate program. check_output captures its displayed text. The -C option tells Git where the disposable repository lives. TemporaryDirectory removes that temporary folder when the block ends. The commit identity applies only to this one demo command. add chooses a file for the next snapshot, and commit records it. status --short compares the working files with saved and staged content. A space then M marks the modified tracked file. Two question marks identify the untracked notes. If Git cannot be found, install Git or use the printed fixture to practice interpreting the statuses. Change the new filename to memo.txt and rerun. The extension below practices a local branch, merge and review record. A reproducible project also records dependency versions, configuration and any random seed, since a commit alone cannot pin an external environment.

## Review a branch with its configuration and environment

A branch names a line of commits. The main branch contains the recorded configuration and pinned NumPy requirement. The improve-check branch adds one reviewed expectation. The three-dot diff shows what the branch changes from its common ancestor with main. The merge brings that change back. A pull request adds a shared discussion and review record around such a comparison on a hosting platform. Before merging, a reviewer checks the objective, changed inputs, exact output, tests and compatibility. Conflicting edits require a reasoned resolution, then the affected calculations must be rerun. Pinning a package constrains one version, while a complete environment capture also records Python, operating system and dependent packages. A seed controls a generator's random sequence within its implementation. It does not by itself control every source of nondeterminism. This example creates and removes a disposable repository and sends no external request.

Save or open [git_extensions.py](examples/git_extensions.py) and run `python 01-prerequisites-programming-and-tooling/03-supporting-tools/examples/git_extensions.py` from the course folder.

```python
import json
from pathlib import Path
import random
import subprocess
import tempfile

def git(folder, *args):
    return subprocess.check_output(["git", "-C", str(folder), "-c", "user.name=Course", "-c", "user.email=course@example.invalid", *args], text=True, stderr=subprocess.DEVNULL).strip()

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    git(root, "init", "-b", "main")
    (root/"config.json").write_text(json.dumps({"seed":7,"multiplier":2}), encoding="utf-8")
    (root/"requirements.txt").write_text("numpy==2.2.3\n", encoding="utf-8")
    git(root, "add", ".")
    git(root, "commit", "-m", "Record inputs")
    git(root, "switch", "-c", "improve-check")
    (root/"review.txt").write_text("Expected doubled input 3 is 6.\n", encoding="utf-8")
    git(root, "add", ".")
    git(root, "commit", "-m", "Add checked expectation")
    print("changed files", git(root, "diff", "--name-only", "main...improve-check"))
    git(root, "switch", "main")
    git(root, "merge", "--no-ff", "improve-check", "-m", "Integrate reviewed check")
    print("review file present", (root/"review.txt").is_file())
    config=json.loads((root/"config.json").read_text())
    first=random.Random(config["seed"]).randint(1,10)
    second=random.Random(config["seed"]).randint(1,10)
    print("seed repeats", first==second)
```

**Guided change.** Change the expected doubled input to four with answer eight in a copy. Inspect the diff before merging and show the final saved line. [Check your answer](solutions/git_extensions.md).

<a id="quiz-1-3-2"></a>

## Practical quiz

> [!TIP]
> Predict status after a fresh commit of data.txt, then an edit to data.txt and creation of draft.txt. Adapt the disposable script and explain which file Git already knows.

Attempt it before opening the answer. Produce the requested values and explain their meaning.

<details><summary><strong>Optional hint</strong></summary>

The first commit tracks data.txt. The new draft has no saved version.

</details>

[Worked answer](solutions/1-3-2.md) · [Fresh retry](practice/1-3-2.md)

You are ready when your values agree with the answer and you can explain each unit or status. If a step needed help, revisit this worked example and try the fresh retry before opening its answer.

[Sources and verified scope](../../docs/chapter-one-tools-sources.md)


[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 14 of 17 in this chapter**
> 📍 Course step 22 of 579 · Current lesson 1.3.2
>
> **[Next → 1.3.3 Run a grouped SQL sum and interpret its rows](03-data-access.md#ask-a-small-database-for-totals)**
>
> [← Previous · 1.3.1 Record the environment that runs your code](01-development-environment.md#record-the-environment-that-runs-your-code)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-3-2)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1-3-2.png)

<!-- learning-navigation: end 1.3.2 bottom -->
