<!-- node-id: 2.1.4; role: section -->
# Solve a small prediction system

**By the end of this unit, you can calculate a fitted value, its residual and the sum of squared residuals.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.1 Linear Algebra](README.md#linear-algebra-calculate-with-ordered-measurements) → 2.1.4 Linear Algebra in ML

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.1 · Linear algebra: calculate with ordered measurements](README.md#linear-algebra-calculate-with-ordered-measurements) → 2.1.4 · Linear Algebra in ML. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.1 · Linear Algebra](README.md#linear-algebra-calculate-with-ordered-measurements) introduces how to assemble an ordered input vector and trace how it contributes to a score.

**Before you start.** A row of numbers keeps its entries in an agreed order. A formula names the operations to perform on those entries. [Revisit 1.2.1 · NumPy](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column).

<!-- unit-reading-map -->

**In this unit**

[1. Solve a small prediction system](#lesson-2-1-4-part-1) · [2. Work it out · Calculate a fitted value, its residual and the sum of squared residuals](#lesson-2-1-4-part-2) · [3. From the saved model to the browser](#lesson-2-1-4-part-3) · [Practice and answers](#lesson-2-1-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 6 of 21 in this chapter**
> 📍 Course step 31 of 579 · Current lesson 2.1.4
>
> **[Next → 2.2 Calculus: measure how a small change matters](../02-calculus/README.md#calculus-measure-how-a-small-change-matters)**
>
> [← Previous · 2.1.3 Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-1-4)

<!-- learning-navigation: end 2.1.4 top -->

</details>

<a id="lesson-2-1-4-part-1"></a>

<p class="lesson-band"><strong>Section 2.1.4 / Steps 1–3 · Solve a small prediction system</strong></p>

<a id="lesson-2-1-4-step-1"></a>

## 1. Introduction: build intuition

Try assigning one fixed guess to phone and another to email. Which two guesses fit these four outcomes as closely as possible? You can solve the small system by hand.

<a id="lesson-2-1-4-step-2"></a>

## 2. What it is and why it matters

Least squares chooses coefficients that minimize the sum of squared residuals. A residual is observed outcome minus fitted value. A channel-indicator matrix gives each channel its own prediction, so each coefficient is that channel’s observed mean in this miniature fit.

<a id="lesson-2-1-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a small numerical case to check signs and units. A correct calculation on one case does not establish accuracy on new calls.

Use least squares for a numerical approximation when that error is appropriate. A linear model for binary outcomes can give values outside the probability range on new designs. The full course classifier uses logistic regression and separate calibration.

<a id="lesson-2-1-4-part-2"></a>

<p class="lesson-band"><strong>Section 2.1.4 / Steps 4–5 · Work it out · Calculate a fitted value, its residual and the sum of squared residuals</strong></p>

<a id="lesson-2-1-4-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The phone pair has outcomes 1 and 0. The email pair has 0 and 1. Guessing one constant for either pair must leave some error. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-2-1-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two otherwise identical cases have outcomes 0 and 1. Use this case to calculate a fitted value, its residual and the sum of squared residuals.

**Worked reasoning.** At a fitted value of one half their residuals are minus and plus one half. Their squared contributions add to one half.

For phone, the two squared differences at guess 0.5 are 0.25 and 0.25. At guess 0 they are 1 and 0. The complete system has two nonoverlapping columns and the equations are 2 × email guess = 1 and 2 × phone guess = 1. Solve each to get 0.5. The script uses a numerical least-squares solver.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    channel_means = np.linalg.lstsq(matrix, y, rcond=None)[0]
    print("2.1.4 least-squares email, phone:", np.round(channel_means, 6).tolist())

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

Can one intercept and one rate explain three packing times? Inputs are one, two and three parcels, with times three, five and seven minutes. The design matrix has rows [1, parcels]. The first column allows an intercept. One plus twice each parcel count reproduces the times, so coefficients are [1, 2]. The array X has n rows and d columns, read as n observations and d features.

At a least-squares solution the residual is perpendicular to each column, giving X-transpose X beta = X-transpose y. Computing the inverse of X-transpose X requires full column rank and can worsen roundoff. Use a least-squares solver based on stable decompositions. Duplicating the parcel column makes two coefficients interchangeable. Their sum must be two; the minimum Euclidean norm choice splits that into one and one. A pseudoinverse also returns that minimum-norm solution. Covariance records how centered features move together. Embeddings represent items as vectors so distances can compare them; the distance meaning depends on the representation and scaling.

![Parcels 1,2,3. Minutes 3,5,7. Fit intercept + slope. Coefficients [1,2].](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.1.4.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/01-linear-algebra/examples/2.1.4.py`.

```python
import numpy as np
X = np.array([[1., 1.], [1., 2.], [1., 3.]])
y = np.array([3., 5., 7.])
beta, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
print(np.round(beta, 6).tolist(), rank)
duplicated = np.column_stack([X, X[:, 1]])
b, _, rank2, _ = np.linalg.lstsq(duplicated, y, rcond=None)
print(np.round(b, 6).tolist(), rank2)
assert np.allclose(b, np.linalg.pinv(duplicated) @ y)
assert np.allclose(X @ beta, y)
```

Expected output

```text
[1.0, 2.0] 2
[1.0, 1.0, 1.0] 2
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

**Pseudoinverses.** If two identical columns require w₁ + w₂ = 2, both (2,0) and (1,1) fit. The Moore–Penrose solution picks (1,1), which has the smallest Euclidean norm. Try a target of four: the minimum-norm answer becomes (2,2).

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.1.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>X</code> | <code>[[1, 1], [1, 2], [1, 3]]</code> |
| Line 3 · <code>y</code> | <code>[3, 5, 7]</code> |
| Line 7 · <code>rank2</code> | <code>2</code> |
| Terminal · final line | <code>[1.0, 1.0, 1.0] 2</code> |

</details>

<a id="lesson-2-1-4-part-3"></a>

<p class="lesson-band"><strong>Section 2.1.4 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-1-4-step-6"></a>

## 6. Show how to apply the concept to a model

This four-row training demonstration estimates channel means. The frozen pipeline also uses the contact count and a later calibration cohort. Compare methods only after defining the same training and evaluation sets; the two 0.5 values are not a performance result. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-1-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The miniature fit predicts 0.5 for email on this slice. Sending 1/email to the actual API gives about 0.330067 from the full model. The response version identifies which calculation produced the displayed number. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-1-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Least squares chooses coefficients that minimize the sum of squared residuals.

**Check your understanding.** Why can each channel’s coefficient be solved independently in this matrix?

**Try it.** Calculate the total squared residual across all four rows at the fitted miniature solution.

[Check the shared-project answers](../shared-project-answers.md#answer-2-1-4)

<a id="quiz-2-1-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use times [4, 7, 10] for the same parcel counts. Find coefficients with and without the duplicated column. Explain the rank. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.1.4.md) · [Fresh retry](practice/2.1.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can calculate a fitted value, its residual and the sum of squared residuals** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.2 · Calculus](../02-calculus/README.md#calculus-measure-how-a-small-change-matters). There you will compare the loss of two guesses for the same outcomes.

<!-- learning-navigation: start 2.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 6 of 21 in this chapter**
> 📍 Course step 31 of 579 · Current lesson 2.1.4
>
> **[Next → 2.2 Calculus: measure how a small change matters](../02-calculus/README.md#calculus-measure-how-a-small-change-matters)**
>
> [← Previous · 2.1.3 Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-1-4)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.4.png)

<!-- learning-navigation: end 2.1.4 bottom -->
