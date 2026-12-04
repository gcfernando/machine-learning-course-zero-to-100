<!-- node-id: 1.3.2; role: section -->
# Inspect a saved revision

**By the end of this unit, you can identify which project artifact changed between two runs.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.3 Supporting Tools](README.md#move-a-record-between-representations) → 1.3.2 Version Control and Collaboration

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.3.2 · Version Control and Collaboration.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.3 · Supporting Tools](README.md#move-a-record-between-representations) introduces how to turn a raw row into a request that can be exchanged between programs.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect a saved revision](#lesson-1-3-2-part-1) · [2. Work it out · Identify which project artifact changed between two runs](#lesson-1-3-2-part-2) · [3. From the saved model to the browser](#lesson-1-3-2-part-3) · [Practice and answers](#lesson-1-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-1-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 1.3.2 / Steps 1–3 · Inspect a saved revision</strong></p>

<a id="lesson-1-3-2-step-1"></a>

## 1. Introduction: build intuition

A reviewer changes one line in the browser and another person replaces a data file. Both edits can change a result, but they call for different checks. You’ll identify which artifact changed before interpreting a prediction.

<a id="lesson-1-3-2-step-2"></a>

## 2. What it is and why it matters

Version control records related file changes as revisions. A diff shows changed lines. A digest is a compact fingerprint of file bytes. A trusted expected digest can detect a change even when two files look alike on screen.

<a id="lesson-1-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

Use Git status and a diff for human-readable edits. Use a digest for exact identity, including line endings. A matching digest tells you which bytes you have. It cannot tell you whether the data collection was scientifically sound.

<a id="lesson-1-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 1.3.2 / Steps 4–5 · Work it out · Identify which project artifact changed between two runs</strong></p>

<a id="lesson-1-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The two leading phone records have distinct call IDs and outcomes even though the predictor sees the same features. A change to either target would be an important data edit despite an unchanged-looking browser display. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two files have the same name. Use this case to identify which project artifact changed between two runs.

**Worked reasoning.** How can you check whether the contents changed? Compare their content fingerprints separately for the data and the saved model.

Locate the CSV and calculate its SHA-256 digest, as the chapter program does with `hashlib`. Compare it with `raw_sha256` in the contract report. For a proposed source change, inspect `git diff` on that file. Keep a proposed model artifact distinct from the trusted original during review.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.3.2**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    print("1.3.2 raw file SHA-256:", hashlib.sha256((ROOT / "data/raw.csv").read_bytes()).hexdigest())

### Miniature worked example and further practice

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

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.3.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>M count.txt</code> |
| Terminal · final line | <code>?? notes.txt</code> |

</details>

<a id="lesson-1-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 1.3.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

The project checks a fresh training run against a fixed approved artifact. The startup check refuses altered model bytes. If only a paragraph or label changes, replaying the same request provides a concrete check that the scoring path remains consistent. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Include model version `pre-call-model-1` with a reported 29.5% so a colleague can replay blank/phone. A stale HTML label calls for a client diff. A backend digest error calls for checking the approved model file. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Locate the CSV and calculate its SHA-256 digest, as the chapter program does with `hashlib`.

**Check your understanding.** Could a page edit change the display without changing the model bytes?

**Try it.** Name one command or recorded value that distinguishes a changed CSV from a changed model file.

[Check the shared-project answers](../shared-project-answers.md#answer-1-3-2)

<a id="quiz-1-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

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

**You’re ready to continue when you can identify which project artifact changed between two runs** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.3.3 · Data Access](03-data-access.md#ask-a-small-database-for-totals). There you will count events and positive outcomes within one group of a table.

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
