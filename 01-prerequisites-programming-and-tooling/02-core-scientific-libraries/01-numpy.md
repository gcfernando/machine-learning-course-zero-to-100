<!-- node-id: 1.2.1; role: section -->
# Read an array by row and column

**By the end of this unit, you can write a channel as an ordered row of numerical indicators.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.2 Core Scientific Libraries](README.md#choose-a-tool-for-a-small-table) → 1.2.1 NumPy

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.2.1 · NumPy.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.2 · Core Scientific Libraries](README.md#choose-a-tool-for-a-small-table) introduces how to choose a Python library for reading a table, calculating a number or drawing a figure.

**Before you start.** A table organizes observations in rows and fields in columns. An array holds values in numbered positions. [Revisit 1.1 · Python for Machine Learning](../01-python-for-machine-learning/README.md#python-for-machine-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Read an array by row and column](#lesson-1-2-1-part-1) · [2. Work it out · Write a channel as an ordered row of numerical indicators](#lesson-1-2-1-part-2) · [3. From the saved model to the browser](#lesson-1-2-1-part-3) · [Practice and answers](#lesson-1-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 1.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 7 of 17 in this chapter**
> 📍 Course step 15 of 579 · Current lesson 1.2.1
>
> **[Next → 1.2.2 Filter a DataFrame and preserve row identity](02-pandas-and-polars.md#select-rows-from-a-named-table)**
>
> [← Previous · 1.2 Trace values through a column calculation](README.md#choose-a-tool-for-a-small-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-2-1)

<!-- learning-navigation: end 1.2.1 top -->

</details>

<a id="lesson-1-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 1.2.1 / Steps 1–3 · Read an array by row and column</strong></p>

<a id="lesson-1-2-1-step-1"></a>

## 1. Introduction: build intuition

Imagine a grid with one row per call and a column for each possible channel. You’ll locate the first email using its two coordinates.

<a id="lesson-1-2-1-step-2"></a>

## 2. What it is and why it matters

An array is a rectangular collection of values. Its shape gives the number of entries along each direction. Here four calls and two channel indicators give shape (4, 2). An indicator is 1 when a category matches and 0 otherwise.

<a id="lesson-1-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use labels to select named fields and positions for numerical operations. Check the names and order when moving from one representation to the other.

Use arrays when rows share a fixed numerical layout. Keep column names separately because an array index is just a position. A table is easier to read when labels change or columns have different types.

<a id="lesson-1-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 1.2.1 / Steps 4–5 · Work it out · Write a channel as an ordered row of numerical indicators</strong></p>

<a id="lesson-1-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The first two channels are phone and the next two are email. With columns ordered email, phone, the first row is [0, 1] and the third is [1, 0]. Reversing the column descriptions would reverse their meaning. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write the headings email and phone. Use this case to write a channel as an ordered row of numerical indicators.

**Worked reasoning.** Which box gets a 1 for phone? Under those headings the row is [0, 1]. Swapping only the headings changes its meaning.

Write the two category names across the top. For each channel compare it with each header, writing 1 on a match and 0 otherwise. `indicators[2]` means the third row because indexing starts at zero. The result is [1, 0].

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.2.1**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    channels = [r["channel"] for r in rows]
    indicators = np.array([[int(name == "email"), int(name == "phone")] for name in channels])
    print("1.2.1 shape, third row:", indicators.shape, indicators[2].tolist())

### Miniature worked example and further practice

[Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

Where is the second van's count for day one? You need the previous topic and Python lists. NumPy stores a numerical grid in an array. This grid has vans as rows and days as columns. Van A carried 2 then 3 parcels. Van B carried 4 then 5.

Write the two rows on paper. There are two rows and two columns, so its shape is (2, 2). Python positions start at zero. Row position 1 is the second van and column position 0 is day one. That cell contains four parcels.

![Day columns = day 1, day 2; Row 0, van A = 2 parcels, 3 parcels; Row 1, van B = 4 parcels, 5 parcels; Cell [1, 0] = 4 parcels.](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2-1.png)

Read the boxes from top to bottom. Cell [1, 0] = 4 parcels is the result to check. The labels above preserve the input names and units.

## Run and inspect

Use the course folder as your working directory. Save or open [examples/1-2-1.py](examples/1-2-1.py). Run `python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/1-2-1.py`.

```python
import numpy as np
counts = np.array([[2, 3], [4, 5]], dtype=np.int64)
print(counts.shape)
print(counts[1, 0])
print((counts + 1).tolist())
```

The expected terminal output is

```text
(2, 2)
4
[[3, 4], [5, 6]]
```

import loads the installed library. as np gives it a short local name. array makes the grid and int64 selects signed whole-number storage. shape reports rows then columns. The comma in [1, 0] separates row and column positions. Adding 1 broadcasts the same one-parcel increment to every cell. tolist displays the result as ordinary Python rows. Replace the first row with [3, 4] and check the new grid. An IndexError at row 2 means the requested third row does not exist. Use row positions 0 and 1.

## Extend the grid without losing its row meaning

Read the two rows as van A's counts 2 and 3 and van B's counts 4 and 5. A colon selects all positions, so values[:,0] takes the first column [2,4]. Adding [10,20] adds one allowance per day across both vans. Matrix multiplication weights each row by [1,2], producing 8 and 14. The diagonal system asks for one times x equals three and two times y equals eight, giving x=3 and y=4. A linear solver works directly on those equations. An inverse also represents a reversal when it exists, but solving avoids explicitly forming an inverse. A seeded generator repeats its draws in the same recorded NumPy environment.

Save or open [array_extensions.py](examples/array_extensions.py) and run `python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/array_extensions.py` from the course folder.

```python
import numpy as np
values = np.array([[2, 3], [4, 5]], dtype=np.float64)
print(values[:, 0].tolist())
print((values + np.array([10, 20])).tolist())
print((values @ np.array([1, 2])).tolist())
print(np.linalg.solve(np.array([[1., 0.], [0., 2.]]), [3., 8.]).tolist())
rng = np.random.default_rng(42)
draw = rng.integers(0, 10, size=3)
print(draw.tolist())
```

**Guided change.** Change the first row to [1,4], predict the slice and weighted first-row result, then run. Answer and retry are in [the extension key](solutions/array_extensions.md).

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>counts</code> | <code>[[2, 3], [4, 5]]</code> |
| Terminal · final line | <code>[[3, 4], [5, 6]]</code> |

</details>

<a id="lesson-1-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 1.2.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

The full fitted design has one more column in front: scaled contact count. The exported model stores category order along with its coefficients. Supplying the right values in the wrong order applies the wrong coefficients. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A user supplies the name email. The backend constructs the two indicators internally from the saved order, so the browser can keep sending a named field. With count 1 the resulting response displays 33.0%. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Write the two category names across the top.

**Check your understanding.** What do the two numbers in shape (4, 2) count?

**Try it.** Find the indicators for the second call. Explain what happens to their interpretation if you silently swap the headers.

[Check the shared-project answers](../shared-project-answers.md#answer-1-2-1)

<a id="quiz-1-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use rows [1, 6] and [3, 8]. Print shape, cell [0, 1], and the grid after adding two parcels to every cell. Explain which day and van the selected cell describes.

Attempt it before opening the answer. Produce the requested values and explain their meaning.

<details><summary><strong>Optional hint</strong></summary>

The first row has position zero. The second day has position one.

</details>

[Worked answer](solutions/1-2-1.md) · [Fresh retry](practice/1-2-1.md)

You are ready when your values agree with the answer and you can explain each unit or status. If a step needed help, revisit this worked example and try the fresh retry before opening its answer.

[Sources and verified scope](../../docs/chapter-one-tools-sources.md)


[Chapter completion sources](../completion-sources.md)

**You’re ready to continue when you can write a channel as an ordered row of numerical indicators** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.2.2 · pandas and Polars](02-pandas-and-polars.md#select-rows-from-a-named-table). There you will filter rows by channel while preserving the identities needed to recover their outcomes.

<!-- learning-navigation: start 1.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 7 of 17 in this chapter**
> 📍 Course step 15 of 579 · Current lesson 1.2.1
>
> **[Next → 1.2.2 Filter a DataFrame and preserve row identity](02-pandas-and-polars.md#select-rows-from-a-named-table)**
>
> [← Previous · 1.2 Trace values through a column calculation](README.md#choose-a-tool-for-a-small-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-2-1)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2-1.png)

<!-- learning-navigation: end 1.2.1 bottom -->
