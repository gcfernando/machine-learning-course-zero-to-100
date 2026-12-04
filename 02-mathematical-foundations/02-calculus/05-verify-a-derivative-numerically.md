<!-- node-id: 2.2.5; role: section -->
# Verify a derivative numerically

**By the end of this unit, you can check the direction of a derivative using two nearby loss values.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.2 Calculus](README.md#calculus-measure-how-a-small-change-matters) → 2.2.5 Verify a Derivative Numerically

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.2 · Calculus: measure how a small change matters](README.md#calculus-measure-how-a-small-change-matters) → 2.2.5 · Verify a Derivative Numerically. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.2 · Calculus](README.md#calculus-measure-how-a-small-change-matters) introduces how to compare the loss of two guesses for the same outcomes.

**Before you start.** A slope compares a change in output with the change in input that produced it. A derivative describes that slope very close to a given point. [Revisit 2.1 · Linear Algebra](../01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Verify a derivative numerically](#lesson-2-2-5-part-1) · [2. Work it out · Check the direction of a derivative using two nearby loss values](#lesson-2-2-5-part-2) · [3. From the saved model to the browser](#lesson-2-2-5-part-3) · [Practice and answers](#lesson-2-2-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 12 of 21 in this chapter**
> 📍 Course step 37 of 579 · Current lesson 2.2.5
>
> **[Next → 2.3 Optimization: choose a setting by a declared objective](../03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective)**
>
> [← Previous · 2.2.4 Matrix calculus and automatic differentiation](04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2-5)

<!-- learning-navigation: end 2.2.5 top -->

</details>

<a id="lesson-2-2-5-part-1"></a>

<p class="lesson-band"><strong>Section 2.2.5 / Steps 1–3 · Verify a derivative numerically</strong></p>

<a id="lesson-2-2-5-step-1"></a>

## 1. Introduction: build intuition

Your hand calculation says the slope is −0.5. Before letting an optimizer use it, try nearby guesses and see whether the loss actually changes as predicted.

<a id="lesson-2-2-5-step-2"></a>

## 2. What it is and why it matters

A centered finite difference estimates a derivative by dividing the change between L(q+h) and L(q−h) by 2h. The positive number h is a chosen displacement. Both evaluations must use the same observations and function.

<a id="lesson-2-2-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a slope to understand a small change. For a large change, calculate the result again because the slope can vary.

Use this as a check on a differentiable calculation. Too large a step can include curvature effects; too small a step can lose precision when subtracting nearly equal floating-point numbers. At a boundary you may need a one-sided check.

<a id="lesson-2-2-5-part-2"></a>

<p class="lesson-band"><strong>Section 2.2.5 / Steps 4–5 · Work it out · Check the direction of a derivative using two nearby loss values</strong></p>

<a id="lesson-2-2-5-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

Use q=0.25, well inside the allowed interval, for the four training calls. Replacing the calls between the two runs would mix input variation with the effect of changing q. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-2-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the loss on the right is larger, what sign should a slope have?

**Worked reasoning.** Subtract left loss from right loss and divide by a positive distance. Reversing only the numerator flips the sign.

Manually choose h=0.01. L(0.26)=0.3076 and L(0.24)=0.3176. Their difference divided by 0.02 gives −0.5. The script uses h=0.0001 and checks closeness to the derivative propagated through the calculation.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    h = 0.0001
    finite = (squared_loss(q + h, y) - squared_loss(q - h, y)) / (2 * h)
    print("2.2.5 centered difference:", round(finite, 8))
    assert np.isclose(finite, propagated)

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

Did the chain rule keep the factor from the input? A model predicts w times x with x=2, target y=3 and weight w=1. The prediction is two and error minus one. Squared error is one. Differentiating the square gives twice the error. Differentiating prediction with respect to w gives x. Multiplying gives -4. Omitting x would give -2.

A central finite difference compares the loss at w+h and w-h. The gradient has the same shape as the parameter. Check shapes before trusting numerical agreement because array broadcasting can hide mistakes. A large h approximates a wide interval; a tiny h subtracts nearly equal floating-point numbers and magnifies rounding. Compare several scales and use both relative and absolute tolerances. An accidental shape (1,1) gradient for a shape (1,) weight should be rejected even if its number looks right.

![w=1; x=2; target=3. Prediction 2; error -1. Loss 1. Gradient 2 x (-1) x 2 = -4.](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.5.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.5.py`.

```python
import numpy as np
w = np.array([1.])
x, y = 2., 3.
def loss(weight):
    return float((weight[0] * x - y)**2)
gradient = 2 * (w*x-y) * x
assert gradient.shape == w.shape
print(loss(w), gradient.tolist())
for h in [.1, 1e-4, 1e-8]:
    numeric = (loss(w+h)-loss(w-h))/(2*h)
    print(h, round(numeric, 6))
    assert np.isclose(numeric, gradient[0], rtol=1e-6, atol=1e-6)
```

Expected output

```text
1.0 [-4.0]
0.1 -4.0
0.0001 -4.0
1e-08 -4.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.2.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>w</code> | <code>[1]</code> |
| Line 3 · <code>x</code> | <code>2</code> |
| Line 6 · <code>gradient</code> | <code>[-4]</code> |
| Terminal · final line | <code>1e-08 -4.0</code> |

</details>

<a id="lesson-2-2-5-part-3"></a>

<p class="lesson-band"><strong>Section 2.2.5 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-2-5-step-6"></a>

## 6. Show how to apply the concept to a model

Gradient checks test training code. They do not measure performance and should not be run by fitting on the final evaluation group. The approved service uses the previously fitted values and can be verified independently by comparing predictions. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-2-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use the numerical check on q offline. Passing a fractional contact count such as 0.2501 to the API would test input validation, not a derivative. The endpoint correctly rejects it. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-2-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A centered finite difference estimates a derivative by dividing the change between L(q+h) and L(q−h) by 2h.

**Check your understanding.** What must stay identical between the plus-h and minus-h evaluations?

**Try it.** Repeat the manual calculation with the two losses interchanged. Explain the sign error.

[Check the shared-project answers](../shared-project-answers.md#answer-2-2-5)

<a id="quiz-2-2-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change x to 3 while keeping w=1,y=3. Predict loss and gradient, then check all three finite differences. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.5.md) · [Fresh retry](practice/2.2.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can check the direction of a derivative using two nearby loss values** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.3 · Optimization Foundations](../03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective). There you will choose a guess by comparing its training loss with another candidate’s.

<!-- learning-navigation: start 2.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 12 of 21 in this chapter**
> 📍 Course step 37 of 579 · Current lesson 2.2.5
>
> **[Next → 2.3 Optimization: choose a setting by a declared objective](../03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective)**
>
> [← Previous · 2.2.4 Matrix calculus and automatic differentiation](04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2-5)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.5.png)

<!-- learning-navigation: end 2.2.5 bottom -->
