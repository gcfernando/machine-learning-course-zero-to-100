<!-- node-id: 2.1.3; role: section -->
# Decompose a matrix into simpler maps

**By the end of this unit, you can describe what information a reduced matrix representation keeps.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.1 Linear Algebra](README.md#linear-algebra-calculate-with-ordered-measurements) → 2.1.3 Matrix Decompositions

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.1 · Linear algebra: calculate with ordered measurements](README.md#linear-algebra-calculate-with-ordered-measurements) → 2.1.3 · Matrix Decompositions. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.1 · Linear Algebra](README.md#linear-algebra-calculate-with-ordered-measurements) introduces how to assemble an ordered input vector and trace how it contributes to a score.

**Before you start.** A row of numbers keeps its entries in an agreed order. A formula names the operations to perform on those entries. [Revisit 1.2.1 · NumPy](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column).

<!-- unit-reading-map -->

**In this unit**

[1. Decompose a matrix into simpler maps](#lesson-2-1-3-part-1) · [2. Work it out · Describe what information a reduced matrix representation keeps](#lesson-2-1-3-part-2) · [3. From the saved model to the browser](#lesson-2-1-3-part-3) · [Practice and answers](#lesson-2-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 5 of 21 in this chapter**
> 📍 Course step 30 of 579 · Current lesson 2.1.3
>
> **[Next → 2.1.4 Solve a small prediction system](04-solve-a-small-prediction-system.md#solve-a-small-prediction-system)**
>
> [← Previous · 2.1.2 Vector spaces and projections](02-vector-spaces-and-projections.md#vector-spaces-and-projections)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-1-3)

<!-- learning-navigation: end 2.1.3 top -->

</details>

<a id="lesson-2-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 2.1.3 / Steps 1–3 · Decompose a matrix into simpler maps</strong></p>

<a id="lesson-2-1-3-step-1"></a>

## 1. Introduction: build intuition

Imagine drawing the email and phone directions on two strips of paper. Neither overlaps the other, and each covers two calls. You’ll check whether one direction dominates enough to keep it alone.

<a id="lesson-2-1-3-step-2"></a>

## 2. What it is and why it matters

A singular value tells how strongly a matrix stretches a unit direction. Singular value decomposition factors a matrix into orthogonal directions, their nonnegative stretches and new directions. Rank counts independent directions with nonzero stretch.

<a id="lesson-2-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a small numerical case to check signs and units. A correct calculation on one case does not establish accuracy on new calls.

Use a decomposition when studying redundancy or compression. A large gap between stretches can justify investigating a smaller representation. Equal stretches give no size-based preference for one direction.

<a id="lesson-2-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 2.1.3 / Steps 4–5 · Work it out · Describe what information a reduced matrix representation keeps</strong></p>

<a id="lesson-2-1-3-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

Each indicator column contains two ones and two zeros. The two columns never have a 1 in the same row. The missing counts in the other raw column play no part in this channel-only calculation. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-2-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** What could one email-indicator column distinguish?

**Worked reasoning.** It separates email from phone in a two-channel table. It cannot also carry the earlier-contact count.

Square and add a column’s entries: 1² + 1² = 2. Its length is √2, about 1.414214. The other column has the same length and the cross-product is zero. Consequently both singular values equal √2. NumPy checks this explicitly.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    singular_values = np.linalg.svd(matrix, compute_uv=False)
    print("2.1.3 singular values:", np.round(singular_values, 6).tolist())

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

What happens when a map stretches one direction more than another? The diagonal matrix with entries 3 and 1 stretches horizontal distance by three and leaves vertical distance unchanged. Its eigenvectors keep their directions, and its eigenvalues are the stretch factors. General square maps can require complex eigenvectors or lack a full eigenbasis. Singular value decomposition works for rectangular maps too. It writes A as U times a diagonal stretch S times V-transpose, with nonnegative stretches and orthonormal directions.

Keeping only the largest singular value yields a rank-one approximation. This is the least squared-error rank-one reconstruction. PCA applies this idea after centering feature columns. QR splits a matrix into orthonormal columns and an upper triangular factor. LU uses triangular factors with permutation when needed. Cholesky writes a symmetric positive definite matrix as L times L-transpose. Factorizations support solving systems without explicitly computing an inverse. Check reconstruction and residuals using a tolerance.

![Diagonal map [3,1]. Singular values 3 and 1. Keep first stretch. Approximation diagonal [3,0].](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.1.3.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/01-linear-algebra/examples/2.1.3.py`.

```python
import numpy as np
from scipy.linalg import lu
A = np.array([[3., 0.], [0., 1.]])
U, s, Vt = np.linalg.svd(A)
rank_one = np.outer(U[:, 0] * s[0], Vt[0])
print(s.tolist(), rank_one.tolist())
Q, R = np.linalg.qr(A)
P, L, upper = lu(A)
C = np.linalg.cholesky(A)
assert np.allclose(Q @ R, A)
assert np.allclose(P @ L @ upper, A)
assert np.allclose(C @ C.T, A)
print(np.linalg.eigvalsh(A).tolist())
```

Expected output

```text
[3.0, 1.0] [[3.0, 0.0], [0.0, 0.0]]
[1.0, 3.0]
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>A</code> | <code>[[3, 0], [0, 1]]</code> |
| Line 4 · <code>U</code> | <code>[[1, 0], [0, 1]]</code> |
| Line 9 · <code>C</code> | <code>[[1.73205, 0], [0, 1]]</code> |
| Terminal · final line | <code>[1.0, 3.0]</code> |

</details>

<a id="lesson-2-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 2.1.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

Dropping either of these two directions would discard channel information. Equal stretches alone do not pick a preferred rank-one representation. The approved pipeline preserves both indicators; the miniature matrix decomposition has no fitted role in it. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Both email and phone remain in the saved category list. A client gets no compression setting. A new string becomes an unknown-category warning through the established path, independent of the decomposition exercise. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A singular value tells how strongly a matrix stretches a unit direction.

**Check your understanding.** What does the equality of the two stretches tell you here?

**Try it.** If only the email column were kept, give the resulting single-number rows for phone and email and state one ambiguity.

[Check the shared-project answers](../shared-project-answers.md#answer-2-1-3)

<a id="quiz-2-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Replace the diagonal entries by 4 and 2. Report singular values, rank-one approximation and omitted squared error. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.1.3.md) · [Fresh retry](practice/2.1.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can describe what information a reduced matrix representation keeps** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.1.4 · Linear Algebra in ML](04-solve-a-small-prediction-system.md#solve-a-small-prediction-system). There you will calculate a fitted value, its residual and the sum of squared residuals.

<!-- learning-navigation: start 2.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 5 of 21 in this chapter**
> 📍 Course step 30 of 579 · Current lesson 2.1.3
>
> **[Next → 2.1.4 Solve a small prediction system](04-solve-a-small-prediction-system.md#solve-a-small-prediction-system)**
>
> [← Previous · 2.1.2 Vector spaces and projections](02-vector-spaces-and-projections.md#vector-spaces-and-projections)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-1-3)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.3.png)

<!-- learning-navigation: end 2.1.3 bottom -->
