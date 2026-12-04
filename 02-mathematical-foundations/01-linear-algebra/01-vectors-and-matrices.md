<!-- node-id: 2.1.1; role: section -->
# Vectors and matrices

**By the end of this unit, you can write one call as a matrix row and identify information omitted by the chosen columns.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.1 Linear Algebra](README.md#linear-algebra-calculate-with-ordered-measurements) → 2.1.1 Vectors and Matrices

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.1 · Linear algebra: calculate with ordered measurements](README.md#linear-algebra-calculate-with-ordered-measurements) → 2.1.1 · Vectors and Matrices. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.1 · Linear Algebra](README.md#linear-algebra-calculate-with-ordered-measurements) introduces how to assemble an ordered input vector and trace how it contributes to a score.

**Before you start.** A row of numbers keeps its entries in an agreed order. A formula names the operations to perform on those entries. [Revisit 1.2.1 · NumPy](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column).

<!-- unit-reading-map -->

**In this unit**

[1. Vectors and matrices](#lesson-2-1-1-part-1) · [2. Work it out · Write one call as a matrix row and identify information omitted by the chosen columns](#lesson-2-1-1-part-2) · [3. From the saved model to the browser](#lesson-2-1-1-part-3) · [Practice and answers](#lesson-2-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 3 of 21 in this chapter**
> 📍 Course step 28 of 579 · Current lesson 2.1.1
>
> **[Next → 2.1.2 Vector spaces and projections](02-vector-spaces-and-projections.md#vector-spaces-and-projections)**
>
> [← Previous · 2.1 Linear algebra: calculate with ordered measurements](README.md#linear-algebra-calculate-with-ordered-measurements)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-1-1)

<!-- learning-navigation: end 2.1.1 top -->

</details>

<a id="lesson-2-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 2.1.1 / Steps 1–3 · Vectors and matrices</strong></p>

<a id="lesson-2-1-1-step-1"></a>

## 1. Introduction: build intuition

Lay the four call cards in a column and mark which of two channels was planned on each. You have built a small matrix without learning any new arithmetic.

<a id="lesson-2-1-1-step-2"></a>

## 2. What it is and why it matters

A matrix is a rectangular table of numbers. Here rows are calls and columns are email and phone. A vector supplies one row’s channel indicators. Shape (4, 2) means four rows and two columns.

<a id="lesson-2-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a small numerical case to check signs and units. A correct calculation on one case does not establish accuracy on new calls.

Use a matrix to apply the same numerical operation to many records. Keep a separate key when you need to recover the call ID. A single row is enough for one request, but training stacks many such rows.

<a id="lesson-2-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 2.1.1 / Steps 4–5 · Work it out · Write one call as a matrix row and identify information omitted by the chosen columns</strong></p>

<a id="lesson-2-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The first two channels are phone and the last two are email. If you stack the correct rows but reverse the header, you will give the same numbers the wrong interpretation. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-2-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Could two rows with the same numerical inputs represent different calls?

**Worked reasoning.** Yes. A matrix containing only model inputs leaves out the event ID and can contain repeated rows.

Encode phone as [0, 1] and email as [1, 0]. Stack the four rows in source order. Adding down each column gives [2, 2]. The column totals recover the two email and two phone opportunities.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    matrix = np.array([[int(name == category) for category in model["categories"]] for name in channels])
    print("2.1.1 channel matrix:", matrix.tolist(), "column totals:", matrix.sum(axis=0).tolist())

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How does a table turn counts into a cost? Two orders contain [2, 3] and [4, 1] items of two products. Prices are [5, 2] currency units per item. The first cost is 2 times 5 plus 3 times 2, which is 16. The second is 22. This multiply-and-add is a dot product. A vector length called L1 adds absolute entries. L2 takes the square root of their squared sum. L-infinity takes the largest absolute entry. These give different notions of distance.

Matrix multiplication combines rows of the left array with columns of the right array. The inner dimensions must agree. A transpose swaps rows and columns. A tensor is an array with any number of axes, including a scalar with none. Identity matrices leave vectors unchanged. Diagonal matrices scale coordinates independently. A symmetric matrix equals its transpose. Orthogonal matrices preserve Euclidean lengths. Positive definite means x-transpose A x is positive for every nonzero x; semidefinite permits zero. An inverse undoes a square full-rank map. A determinant of zero signals a singular square map. The trace sums its diagonal.

![Orders: [2,3], [4,1] items. Prices: [5,2] currency/item. Row dot price vector. Costs: [16,22] currency.](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.1.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/01-linear-algebra/examples/2.1.1.py`.

```python
import numpy as np
orders = np.array([[2., 3.], [4., 1.]])
prices = np.array([5., 2.])
print((orders @ prices).tolist())
print(np.linalg.norm(prices, 1), round(np.linalg.norm(prices), 6), np.linalg.norm(prices, np.inf))
print(orders.T.tolist())
print(round(np.linalg.det(orders)), np.trace(orders))
assert np.allclose(orders @ np.linalg.inv(orders), np.eye(2))
```

Expected output

```text
[16.0, 22.0]
7.0 5.385165 5.0
[[2.0, 4.0], [3.0, 1.0]]
-10 3.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>orders</code> | <code>[[2, 3], [4, 1]]</code> |
| Line 3 · <code>prices</code> | <code>[5, 2]</code> |
| Terminal · final line | <code>-10 3.0</code> |

</details>

<a id="lesson-2-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 2.1.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

The full design matrix used for training adds the scaled count as its first column. The indicator-only matrix here isolates channel for inspection; its shape is smaller than the model’s actual three-feature design. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The form accepts a category name rather than making the user enter two indicator numbers. The backend converts the name with the fitted category order, so the browser and the training code agree. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A matrix is a rectangular table of numbers.

**Check your understanding.** What does the second column total measure?

**Try it.** Write the matrix row for the fourth call and name one fact that this two-number row leaves out.

[Check the shared-project answers](../shared-project-answers.md#answer-2-1-1)

<a id="quiz-2-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change prices to [2, 4]. Calculate both order costs by hand, run the script, and report the three price norms. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.1.1.md) · [Fresh retry](practice/2.1.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can write one call as a matrix row and identify information omitted by the chosen columns** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.1.2 · Vector Spaces](02-vector-spaces-and-projections.md#vector-spaces-and-projections). There you will project outcomes onto one channel indicator and interpret the retained component.

<!-- learning-navigation: start 2.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 3 of 21 in this chapter**
> 📍 Course step 28 of 579 · Current lesson 2.1.1
>
> **[Next → 2.1.2 Vector spaces and projections](02-vector-spaces-and-projections.md#vector-spaces-and-projections)**
>
> [← Previous · 2.1 Linear algebra: calculate with ordered measurements](README.md#linear-algebra-calculate-with-ordered-measurements)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-1-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.1.png)

<!-- learning-navigation: end 2.1.1 bottom -->
