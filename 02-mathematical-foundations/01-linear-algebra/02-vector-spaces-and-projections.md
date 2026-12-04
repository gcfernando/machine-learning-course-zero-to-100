<!-- node-id: 2.1.2; role: section -->
# Vector spaces and projections

**By the end of this unit, you can project outcomes onto one channel indicator and interpret the retained component.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.1 Linear Algebra](README.md#linear-algebra-calculate-with-ordered-measurements) → 2.1.2 Vector Spaces

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.1 · Linear algebra: calculate with ordered measurements](README.md#linear-algebra-calculate-with-ordered-measurements) → 2.1.2 · Vector Spaces. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.1 · Linear Algebra](README.md#linear-algebra-calculate-with-ordered-measurements) introduces how to assemble an ordered input vector and trace how it contributes to a score.

**Before you start.** A row of numbers keeps its entries in an agreed order. A formula names the operations to perform on those entries. [Revisit 1.2.1 · NumPy](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column).

<!-- unit-reading-map -->

**In this unit**

[1. Vector spaces and projections](#lesson-2-1-2-part-1) · [2. Work it out · Project outcomes onto one channel indicator and interpret the retained component](#lesson-2-1-2-part-2) · [3. From the saved model to the browser](#lesson-2-1-2-part-3) · [Practice and answers](#lesson-2-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 4 of 21 in this chapter**
> 📍 Course step 29 of 579 · Current lesson 2.1.2
>
> **[Next → 2.1.3 Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps)**
>
> [← Previous · 2.1.1 Vectors and matrices](01-vectors-and-matrices.md#vectors-and-matrices)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-1-2)

<!-- learning-navigation: end 2.1.2 top -->

</details>

<a id="lesson-2-1-2-part-1"></a>

<p class="lesson-band"><strong>Section 2.1.2 / Steps 1–3 · Vector spaces and projections</strong></p>

<a id="lesson-2-1-2-step-1"></a>

## 1. Introduction: build intuition

Suppose the only pattern you allow is “one number for phone and zero elsewhere”. How much of the four observed outcomes can that pattern describe? You’ll find the nearest such pattern.

<a id="lesson-2-1-2-step-2"></a>

## 2. What it is and why it matters

A vector space is a collection of vectors closed under addition and scaling. All multiples of the phone indicator form a line through zero in four-dimensional space. Projection picks the point on that line with the smallest sum of squared differences from the outcome vector.

<a id="lesson-2-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a small numerical case to check signs and units. A correct calculation on one case does not establish accuracy on new calls.

Use projection to understand what a restricted set of patterns can capture. A phone-only direction cannot also describe the email outcomes. Adding directions increases what can be represented but can also make a model harder to estimate.

<a id="lesson-2-1-2-part-2"></a>

<p class="lesson-band"><strong>Section 2.1.2 / Steps 4–5 · Work it out · Project outcomes onto one channel indicator and interpret the retained component</strong></p>

<a id="lesson-2-1-2-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

Write the phone indicator as v = [1, 1, 0, 0] and the outcomes as y = [1, 0, 0, 1]. The two phone rows disagree, so no multiple of v can match both exactly. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-2-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write an indicator with 1 on email rows and 0 on phone rows. Use this case to project outcomes onto one channel indicator and interpret the retained component.

**Worked reasoning.** Multiplying it by any one number always gives zero on the phone rows. That is a restriction on the fitted pattern.

The dot product v·y is 1 and v·v is 2. Divide 1 by 2 and multiply v by that result. The projected pattern is [0.5, 0.5, 0, 0]. Subtract it from y. Its residual has dot product zero with v, the check for perpendicularity. This formula requires v to be nonzero.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    phone = matrix[:, 1]
    projection = phone * ((phone @ y) / (phone @ phone))
    print("2.1.2 projection on phone:", projection.tolist(), "residual dot phone:", (y - projection) @ phone)

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

Can one movement direction reach every location on a floor? Steps [1, 0] and [0, 1] can reach [3, 2] by taking three of the first and two of the second. A linear combination multiplies directions by numbers and adds them. Their span is every reachable result. A basis is an independent set spanning the space. The floor has dimension two. If the second direction becomes [2, 0], both point along the same line and the rank drops to one.

A matrix's column space contains all its possible outputs. Its null space contains inputs sent to zero. Projection keeps the part of a vector lying in a chosen subspace. Project [3, 2] onto horizontal [1, 0] to get [3, 0]. The remaining [0, 2] is perpendicular, meaning their dot product is zero. Gram–Schmidt makes a perpendicular basis by subtracting each direction's projection on the earlier directions and normalizing what remains. A zero remainder reveals dependence.

![Vector [3,2]. Horizontal projection [3,0]. Perpendicular remainder [0,2]. Dot product of parts = 0.](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.1.2.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/01-linear-algebra/examples/2.1.2.py`.

```python
import numpy as np
v = np.array([3., 2.])
u = np.array([1., 0.])
projection = u * (u @ v) / (u @ u)
print(projection.tolist(), (v - projection).tolist())
A = np.array([[1., 2.], [0., 0.]])
print(np.linalg.matrix_rank(A), (A @ np.array([-2., 1.])).tolist())
assert np.isclose(projection @ (v - projection), 0)
```

Expected output

```text
[3.0, 0.0] [0.0, 2.0]
1 [0.0, 0.0]
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.1.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>v</code> | <code>[3, 2]</code> |
| Line 3 · <code>u</code> | <code>[1, 0]</code> |
| Line 6 · <code>A</code> | <code>[[1, 2], [0, 0]]</code> |
| Terminal · final line | <code>1 [0.0, 0.0]</code> |

</details>

<a id="lesson-2-1-2-part-3"></a>

<p class="lesson-band"><strong>Section 2.1.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

This offline projection uses four known training outcomes. The live classifier has a different set of inputs and loss. Projection helps diagnose what a single direction explains without changing the saved classifier. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A user should still submit a count and channel. Substituting the projected phone coordinate 0.5 as a contact count would violate the integer contract. Valid 1/email continues to use the full model and display 33.0%. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A vector space is a collection of vectors closed under addition and scaling.

**Check your understanding.** Why does the projected value appear twice in the first two positions?

**Try it.** Use the email indicator instead. Give its projected vector for the same outcomes.

[Check the shared-project answers](../shared-project-answers.md#answer-2-1-2)

<a id="quiz-2-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Project [4, 3] onto [0, 1]. Show the projection and remainder and verify perpendicularity. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.1.2.md) · [Fresh retry](practice/2.1.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can project outcomes onto one channel indicator and interpret the retained component** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.1.3 · Matrix Decompositions](03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps). There you will describe what information a reduced matrix representation keeps.

<!-- learning-navigation: start 2.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 4 of 21 in this chapter**
> 📍 Course step 29 of 579 · Current lesson 2.1.2
>
> **[Next → 2.1.3 Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps)**
>
> [← Previous · 2.1.1 Vectors and matrices](01-vectors-and-matrices.md#vectors-and-matrices)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-1-2)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.2.png)

<!-- learning-navigation: end 2.1.2 bottom -->
