<!-- node-id: 2.2.2; role: section -->
# Gradients and second-order changes

**By the end of this unit, you can use a gradient to choose separate adjustments for two guesses.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.2 Calculus](README.md#calculus-measure-how-a-small-change-matters) → 2.2.2 Multivariable Calculus

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.2 · Calculus: measure how a small change matters](README.md#calculus-measure-how-a-small-change-matters) → 2.2.2 · Multivariable Calculus. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.2 · Calculus](README.md#calculus-measure-how-a-small-change-matters) introduces how to compare the loss of two guesses for the same outcomes.

**Before you start.** A slope compares a change in output with the change in input that produced it. A derivative describes that slope very close to a given point. [Revisit 2.1 · Linear Algebra](../01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Gradients and second-order changes](#lesson-2-2-2-part-1) · [2. Work it out · Use a gradient to choose separate adjustments for two guesses](#lesson-2-2-2-part-2) · [3. From the saved model to the browser](#lesson-2-2-2-part-3) · [Practice and answers](#lesson-2-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 9 of 21 in this chapter**
> 📍 Course step 34 of 579 · Current lesson 2.2.2
>
> **[Next → 2.2.3 Integrals as accumulated amounts](03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts)**
>
> [← Previous · 2.2.1 Derivatives from nearby values](01-derivatives-from-nearby-values.md#derivatives-from-nearby-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2-2)

<!-- learning-navigation: end 2.2.2 top -->

</details>

<a id="lesson-2-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 2.2.2 / Steps 1–3 · Gradients and second-order changes</strong></p>

<a id="lesson-2-2-2-step-1"></a>

## 1. Introduction: build intuition

Now give email and phone separate dials. One may need to go up while the other goes down. You’ll read a pair of slopes and then check how rapidly the slopes themselves change.

<a id="lesson-2-2-2-step-2"></a>

## 2. What it is and why it matters

A gradient lists one partial derivative per parameter, holding the others fixed. A Hessian is a matrix of second derivatives describing change in those slopes. Write e for the email guess and p for phone. In this slice the gradient of mean squared loss is [e − 0.5, p − 0.5].

<a id="lesson-2-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a slope to understand a small change. For a large change, calculate the result again because the slope can vary.

Use a gradient to choose a direction in multiple dimensions. Curvature can help choose step size. A Hessian may be expensive for many parameters; this exercise has only two.

<a id="lesson-2-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 2.2.2 / Steps 4–5 · Work it out · Use a gradient to choose separate adjustments for two guesses</strong></p>

<a id="lesson-2-2-2-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

There is one yes and one no for each channel. Changing the email dial affects only two rows. Updating both dials identically would ignore that they started on opposite sides of the observed channel means. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose one channel’s guess is too small and the other’s is too large. Use this case to use a gradient to choose separate adjustments for two guesses.

**Worked reasoning.** A useful adjustment raises the first and lowers the second. Keep the two slope components in that same order.

At [e,p] = [0.25,0.75] the gradient is [−0.25,+0.25]. Increase email and decrease phone to move downhill. Increasing e by 0.1 increases its slope by 0.1 and leaves the phone slope fixed. Thus the Hessian is [[1,0],[0,1]].

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    w = np.array([0.25, 0.75])
    gradient = 2 * matrix.T @ (matrix @ w - y) / len(y)
    hessian = 2 * matrix.T @ matrix / len(y)
    print("2.2.2 gradient and second derivatives:", gradient.tolist(), hessian.tolist())

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

Which of two settings should a model change? Let f(a,b)=a squared plus three b squared. At (1,2), the value is 13. Changing a while holding b fixed gives partial derivative 2a=2. Changing b while holding a fixed gives 6b=12. The gradient [2,12] collects both. Its dot product with a unit direction gives the directional derivative. For direction [1,0], the slope is two.

A Jacobian puts every output's first partial derivatives into rows. For outputs [a+b, a*b], it is [[1,1],[b,a]]. A Hessian is the matrix of second derivatives of a scalar output. Here it is diagonal [2,6]. Taylor's first-order approximation adds gradient dot step. The second-order approximation adds half step-transpose Hessian step. For this quadratic the second-order expression is exact. Backpropagation multiplies Jacobians in reverse computational order to propagate sensitivities from an output to parameters.

![f(1,2) = 13. Gradient [2,12]. Step [.1,-.1]. Linear 12; quadratic 12.04.](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.2.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.2.py`.

```python
import numpy as np
a, b = 1., 2.
g = np.array([2*a, 6*b])
H = np.diag([2., 6.])
step = np.array([.1, -.1])
base = a*a + 3*b*b
linear = base + g @ step
second = linear + .5 * step @ H @ step
actual = (a + step[0])**2 + 3*(b + step[1])**2
print(g.tolist(), round(linear, 6), round(second, 6), round(actual, 6))
assert np.isclose(second, actual)
```

Expected output

```text
[2.0, 12.0] 12.0 12.04 12.04
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>a</code> | <code>1</code> |
| Line 2 · <code>b</code> | <code>2</code> |
| Line 9 · <code>actual</code> | <code>12.04</code> |
| Terminal · final line | <code>[2.0, 12.0] 12.0 12.04 12.04</code> |

</details>

<a id="lesson-2-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 2.2.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

The fixed category order is email, phone here, matching the indicator matrix. Derivatives computed for those miniature probability dials do not replace the live logit coefficients. A training implementation must associate each derivative with its own parameter. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The browser expresses channel by name. Swapping the two derivative entries during hypothetical training could alter future scores; the actual request path reads the already approved weights and performs no derivatives. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A gradient lists one partial derivative per parameter, holding the others fixed.

**Check your understanding.** Which cross-derivative is zero in this two-dial exercise, and why?

**Try it.** At guesses [0.4,0.6], write the gradient and the direction toward smaller loss.

[Check the shared-project answers](../shared-project-answers.md#answer-2-2-2)

<a id="quiz-2-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use step [.2,0]. Calculate first- and second-order predictions and the actual value. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.2.md) · [Fresh retry](practice/2.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can use a gradient to choose separate adjustments for two guesses** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.2.3 · Integral Calculus](03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts). There you will use a signed change to connect two values of a function.

<!-- learning-navigation: start 2.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 9 of 21 in this chapter**
> 📍 Course step 34 of 579 · Current lesson 2.2.2
>
> **[Next → 2.2.3 Integrals as accumulated amounts](03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts)**
>
> [← Previous · 2.2.1 Derivatives from nearby values](01-derivatives-from-nearby-values.md#derivatives-from-nearby-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2-2)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.2.png)

<!-- learning-navigation: end 2.2.2 bottom -->
