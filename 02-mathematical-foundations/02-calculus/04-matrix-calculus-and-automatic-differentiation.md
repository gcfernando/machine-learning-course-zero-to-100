<!-- node-id: 2.2.4; role: section -->
# Matrix calculus and automatic differentiation

**By the end of this unit, you can calculate one row’s contribution to a squared-error gradient.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.2 Calculus](README.md#calculus-measure-how-a-small-change-matters) → 2.2.4 Matrix Calculus

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.2 · Calculus: measure how a small change matters](README.md#calculus-measure-how-a-small-change-matters) → 2.2.4 · Matrix Calculus. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.2 · Calculus](README.md#calculus-measure-how-a-small-change-matters) introduces how to compare the loss of two guesses for the same outcomes.

**Before you start.** A slope compares a change in output with the change in input that produced it. A derivative describes that slope very close to a given point. [Revisit 2.1 · Linear Algebra](../01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Matrix calculus and automatic differentiation](#lesson-2-2-4-part-1) · [2. Work it out · Calculate one row’s contribution to a squared-error gradient](#lesson-2-2-4-part-2) · [3. From the saved model to the browser](#lesson-2-2-4-part-3) · [Practice and answers](#lesson-2-2-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 11 of 21 in this chapter**
> 📍 Course step 36 of 579 · Current lesson 2.2.4
>
> **[Next → 2.2.5 Verify a derivative numerically](05-verify-a-derivative-numerically.md#verify-a-derivative-numerically)**
>
> [← Previous · 2.2.3 Integrals as accumulated amounts](03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2-4)

<!-- learning-navigation: end 2.2.4 top -->

</details>

<a id="lesson-2-2-4-part-1"></a>

<p class="lesson-band"><strong>Section 2.2.4 / Steps 1–3 · Matrix calculus and automatic differentiation</strong></p>

<a id="lesson-2-2-4-step-1"></a>

## 1. Introduction: build intuition

Trace one error through subtraction, squaring and averaging. At each step you can carry a second number that tells how a change in the original guess travels through the calculation.

<a id="lesson-2-2-4-step-2"></a>

## 2. What it is and why it matters

The chain rule combines local derivatives along a calculation. Forward-mode automatic differentiation applies these propagation rules mechanically. A matrix expression performs many identical per-row operations together. We first trace the rules by hand.

<a id="lesson-2-2-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a slope to understand a small change. For a large change, calculate the result again because the slope can vary.

Use derivative propagation when a calculation is built out of differentiable operations. It avoids choosing a numerical perturbation step. Hard decisions such as a contact/no-contact threshold interrupt the smooth calculation.

<a id="lesson-2-2-4-part-2"></a>

<p class="lesson-band"><strong>Section 2.2.4 / Steps 4–5 · Work it out · Calculate one row’s contribution to a squared-error gradient</strong></p>

<a id="lesson-2-2-4-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

All four residuals depend on the same q. For a yes at q = 0.25 the residual is −0.75. For a no it is +0.25. Averaging residuals before squaring would define a different loss. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-2-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For an illustrative no outcome and a guess of one half, prediction minus outcome is one half. Use this case to calculate one row’s contribution to a squared-error gradient.

**Worked reasoning.** Differentiating its square doubles that residual, giving one before any averaging.

Start the derivative trace at 1 because q changes one-for-one with itself. Subtracting the fixed outcome leaves that derivative at 1. Squaring a residual r multiplies the derivative by 2r. The two yes cases contribute −1.5 each and the two no cases +0.5 each. Their mean derivative is −0.5. The Python trace carries value and derivative together.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    # Propagate a value and its derivative through subtraction, squaring and averaging.
    residuals = q - y
    tangent = np.ones(len(y))
    propagated = np.mean(2 * residuals * tangent)
    assert np.isclose(propagated, slope(q, y))
    print("2.2.4 derivative propagated through the mean:", propagated)

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How can you check an entire gradient? For x=[1,2] and diagonal A=[2,3], x-transpose A x is 2 times 1 squared plus 3 times 2 squared, which is 14. The gradient is (A+A-transpose)x=[4,12]. The symmetry shortcut 2Ax applies when A is symmetric. For a linear form a-transpose x the gradient is a.

Forward automatic differentiation carries a value and its directional derivative through each operation. Reverse differentiation carries output sensitivity back to each intermediate. For z=x*x, forward mode with direction one carries dz=2x. Reverse mode starts with sensitivity one at z and sends x along each multiplication branch, giving 2x in total. Forward mode suits few input directions; reverse mode suits scalar losses with many inputs. Both apply chain rules to the executed program, with derivative conventions required at nondifferentiable operations.

![x = [1,2]. A = diagonal [2,3]. Quadratic value = 14. Gradient = [4,12].](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.4.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.4.py`.

```python
import numpy as np
x = np.array([1., 2.])
A = np.diag([2., 3.])
gradient = (A + A.T) @ x
print(float(x @ A @ x), gradient.tolist())
h = 1e-5
numeric = []
for i in range(len(x)):
    delta = np.zeros_like(x)
    delta[i] = h
    numeric.append(((x+delta) @ A @ (x+delta) - (x-delta) @ A @ (x-delta))/(2*h))
assert np.allclose(numeric, gradient, atol=1e-8)
print(np.round(numeric, 6).tolist())
```

Expected output

```text
14.0 [4.0, 12.0]
[4.0, 12.0]
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.2.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>x</code> | <code>[1, 2]</code> |
| Line 3 · <code>A</code> | <code>[[2, 0], [0, 3]]</code> |
| Line 6 · <code>h</code> | <code>1e-05</code> |
| Terminal · final line | <code>[4.0, 12.0]</code> |

</details>

<a id="lesson-2-2-4-part-3"></a>

<p class="lesson-band"><strong>Section 2.2.4 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-2-4-step-6"></a>

## 6. Show how to apply the concept to a model

For separate channel weights w and indicator matrix X, the residual vector is Xw − y. The gradient is (2/n) X-transpose times that vector, where n = 4 calls. Transposing groups contributions by feature. The real classifier trains with its own differentiable objective. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-2-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The server first computes the smooth probability, then compares it to the policy threshold. It returns a Boolean action as well as a probability. Trying to differentiate the displayed action would lose the smooth numerical information used during training. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-2-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The chain rule combines local derivatives along a calculation.

**Check your understanding.** Why does the derivative of the subtraction step equal 1 here?

**Try it.** For a no outcome at q = 0.25, give the residual and its contribution to the derivative before averaging.

[Check the shared-project answers](../shared-project-answers.md#answer-2-2-4)

<a id="quiz-2-2-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Set x=[2,1]. Compute the quadratic value and gradient, then verify both entries numerically. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.4.md) · [Fresh retry](practice/2.2.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can calculate one row’s contribution to a squared-error gradient** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.2.5 · Verify a Derivative Numerically](05-verify-a-derivative-numerically.md#verify-a-derivative-numerically). There you will check the direction of a derivative using two nearby loss values.

<!-- learning-navigation: start 2.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 11 of 21 in this chapter**
> 📍 Course step 36 of 579 · Current lesson 2.2.4
>
> **[Next → 2.2.5 Verify a derivative numerically](05-verify-a-derivative-numerically.md#verify-a-derivative-numerically)**
>
> [← Previous · 2.2.3 Integrals as accumulated amounts](03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2-4)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.4.png)

<!-- learning-navigation: end 2.2.4 bottom -->
