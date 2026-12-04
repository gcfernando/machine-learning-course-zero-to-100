<!-- node-id: 1.2.5; role: section -->
# Trace shape, ownership and memory

**By the end of this unit, you can change a copied input vector and check whether the original vector changed.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.2 Core Scientific Libraries](README.md#choose-a-tool-for-a-small-table) → 1.2.5 Reason About Array and Table Operations

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.2.5 · Reason About Array and Table Operations.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.2 · Core Scientific Libraries](README.md#choose-a-tool-for-a-small-table) introduces how to choose a Python library for reading a table, calculating a number or drawing a figure.

**Before you start.** A table organizes observations in rows and fields in columns. An array holds values in numbered positions. [Revisit 1.1 · Python for Machine Learning](../01-python-for-machine-learning/README.md#python-for-machine-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Trace shape, ownership and memory](#lesson-1-2-5-part-1) · [2. Work it out · Change a copied input vector and check whether the original vector changed](#lesson-1-2-5-part-2) · [3. From the saved model to the browser](#lesson-1-2-5-part-3) · [Practice and answers](#lesson-1-2-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 1.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 11 of 17 in this chapter**
> 📍 Course step 19 of 579 · Current lesson 1.2.5
>
> **[Next → 1.3 Explain a data boundary with a concrete record](../03-supporting-tools/README.md#move-a-record-between-representations)**
>
> [← Previous · 1.2.4 Choose a library around a checked interface](04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-2-5)

<!-- learning-navigation: end 1.2.5 top -->

</details>

<a id="lesson-1-2-5-part-1"></a>

<p class="lesson-band"><strong>Section 1.2.5 / Steps 1–3 · Trace shape, ownership and memory</strong></p>

<a id="lesson-1-2-5-step-1"></a>

## 1. Introduction: build intuition

A classmate makes a trial edit to a row, and suddenly the original table changes too. In an array, a second name can refer to the same storage. You’ll keep a probe separate from the observed data.

<a id="lesson-1-2-5-step-2"></a>

## 2. What it is and why it matters

A view reads and often writes a portion of shared storage. A copy has its own numerical storage. Shape tells you how many entries there are, while ownership tells you whether editing one object can affect another.

<a id="lesson-1-2-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use labels to select named fields and positions for numerical operations. Check the names and order when moving from one representation to the other.

Use a view when a read-only selection should be cheap. Use an explicit copy for a deliberate perturbation. For very large sparse category matrices, storing only nonzero entries can save memory, at the cost of more bookkeeping.

<a id="lesson-1-2-5-part-2"></a>

<p class="lesson-band"><strong>Section 1.2.5 / Steps 4–5 · Work it out · Change a copied input vector and check whether the original vector changed</strong></p>

<a id="lesson-1-2-5-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The first email has indicators [1, 0]. Our constructed probe changes them to [0, 0], the encoding of an unseen channel. The historical email record must remain identifiable as an observed email. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-2-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write [1, 0] on two slips. Use this case to change a copied input vector and check whether the original vector changed.

**Worked reasoning.** Cross out the 1 on only the copy. A second name for the original slip would behave differently because both names refer to the same storage.

Write the original vector on one slip and copy it to another. Cross out the 1 only on the second slip. The script uses `trial = indicators.copy()` before assigning to a cell. It prints [1, 0] for the original and [0, 0] for the probe.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.2.5**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    trial = indicators.copy()
    trial[2, 0] = 0
    print("1.2.5 original and trial:", indicators[2].tolist(), trial[2].tolist())

### Miniature worked example and further practice

What can change when you edit a slice? Finish NumPy indexing first. A view refers to existing storage. A copy owns separate storage.

A 2 by 3 grid contains six int64 values. Each uses eight bytes, so its buffer uses 48 bytes. Taking its first row produces three values. A basic slice is a view. Changing its first value changes the original grid. Make a copy when the next operation should work on independent values. A sparse matrix stores positions as well as nonzero values. It can cost more memory for a tiny dense grid.

![Shape before slice     2 rows by 3 columns. int64 dense buffer     6 * 8 = 48 bytes. First row view         shares original memory. Explicit copy          independent memory](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1.2.5.png)

Read the rows from top to bottom. The printed values are the text equivalent of the diagram. You can compare them with the output below.

## Run the calculation

Use the course folder as your working directory. Install the packages from [the chapter requirements](../requirements.txt) with `python -m pip install -r 01-prerequisites-programming-and-tooling/requirements.txt`. Save or open [the example](examples/1.2.5.py), then run

```powershell
python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/1.2.5.py
```

```python
import numpy as np
from scipy.sparse import csr_matrix
from timeit import repeat

grid = np.arange(6, dtype=np.int64).reshape(2, 3)
view = grid[0, :]
copied = grid[0, :].copy()
view[0] = 9
print(grid.tolist(), copied.tolist())
print(grid.shape, view.shape, grid.dtype.name, grid.nbytes)
print((grid + np.array([10, 20, 30])).tolist())
sparse = csr_matrix(grid)
print("sparse bytes", sparse.data.nbytes + sparse.indices.nbytes + sparse.indptr.nbytes)
counts = np.arange(10_000)
loop = lambda: sum(int(x) * 2 for x in counts)
vector = lambda: int((counts * 2).sum())
assert loop() == vector()
loop_seconds = min(repeat(loop, number=2, repeat=3))
vector_seconds = min(repeat(vector, number=2, repeat=3))
print("same results", loop() == vector())
print("positive measured times", loop_seconds > 0 and vector_seconds > 0)
```

Expected output

```text
[[9, 1, 2], [3, 4, 5]] [0, 1, 2]
(2, 3) (3,) int64 48
[[19, 21, 32], [13, 24, 35]]
sparse bytes 84
same results True
positive measured times True
```

`reshape` interprets the same six sequential values in two rows. The added vector has one value per column and broadcasts across both rows. Shapes must align from the right, with matching dimensions or a size of one. A length-two vector cannot be added to three-column rows. The sparse byte count includes data, indices and row pointers. For memory planning also consider temporary arrays and object overhead. The benchmark repeats each calculation and checks equality before comparing times. To see the actual seconds, add `print(loop_seconds, vector_seconds)`. Concurrency means tasks can make progress in overlapping periods. Parallelism means simultaneous execution on resources. See the efficient-code lesson for thread and process choices.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.2.5.** Timing values describe one execution and vary with the machine and other running work. Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 5 · <code>grid</code> | <code>[[0, 1, 2], [3, 4, 5]]</code> |
| Line 6 · <code>view</code> | <code>[0, 1, 2]</code> |
| Line 19 · <code>vector_seconds</code> | <code>2.5e-05</code> |
| Terminal · final line | <code>positive measured times True</code> |

</details>

<a id="lesson-1-2-5-part-3"></a>

<p class="lesson-band"><strong>Section 1.2.5 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-2-5-step-6"></a>

## 6. Show how to apply the concept to a model

Keeping diagnostic copies separate protects the fitting and evaluation inputs. A probe that mutates a training array can accidentally change the fitted model or contaminate a comparison. The production of a test case does not itself call fit. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-2-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use `post` in the channel field to exercise an unseen value; no one needs to edit a stored email. The backend constructs the new vector for that request and sets the warning. A subsequent ordinary email is still encoded in the fitted order. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-2-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Write the original vector on one slip and copy it to another.

**Check your understanding.** If two variables refer to the same writable data, what could a trial edit do?

**Try it.** Make before-and-after vectors for replacing a known phone category with an unknown category in a copied probe.

[Check the shared-project answers](../shared-project-answers.md#answer-1-2-5)

<a id="quiz-1-2-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change the grid to np.arange(8).reshape(2,4). Keep the first-row slice, replace the broadcast vector by [10,20,30,40], and predict the buffer bytes before running. Attempt this before opening the worked answer.

<details><summary><strong>Optional hint</strong></summary>

Change the input data first. Trace the expression one step at a time, then compare your prediction with the program.
</details>

[Worked answer](solutions/1.2.5.md) · [Fresh retry](practice/1.2.5.md)

You are ready when your changed program runs and you can explain its result. If it differs, revisit the hand calculation, fix one cause and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md)

[Chapter completion sources](../completion-sources.md)

**You’re ready to continue when you can change a copied input vector and check whether the original vector changed** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.3 · Supporting Tools](../03-supporting-tools/README.md#move-a-record-between-representations). There you will turn a raw row into a request that can be exchanged between programs.

<!-- learning-navigation: start 1.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 11 of 17 in this chapter**
> 📍 Course step 19 of 579 · Current lesson 1.2.5
>
> **[Next → 1.3 Explain a data boundary with a concrete record](../03-supporting-tools/README.md#move-a-record-between-representations)**
>
> [← Previous · 1.2.4 Choose a library around a checked interface](04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-2-5)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1.2.5.png)

<!-- learning-navigation: end 1.2.5 bottom -->
