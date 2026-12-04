<!-- node-id: 2.2.3; role: section -->
# Integrals as accumulated amounts

**By the end of this unit, you can use a signed change to connect two values of a function.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.2 Calculus](README.md#calculus-measure-how-a-small-change-matters) → 2.2.3 Integral Calculus

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.2 · Calculus: measure how a small change matters](README.md#calculus-measure-how-a-small-change-matters) → 2.2.3 · Integral Calculus. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.2 · Calculus](README.md#calculus-measure-how-a-small-change-matters) introduces how to compare the loss of two guesses for the same outcomes.

**Before you start.** A slope compares a change in output with the change in input that produced it. A derivative describes that slope very close to a given point. [Revisit 2.1 · Linear Algebra](../01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Integrals as accumulated amounts](#lesson-2-2-3-part-1) · [2. Work it out · Use a signed change to connect two values of a function](#lesson-2-2-3-part-2) · [3. From the saved model to the browser](#lesson-2-2-3-part-3) · [Practice and answers](#lesson-2-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 10 of 21 in this chapter**
> 📍 Course step 35 of 579 · Current lesson 2.2.3
>
> **[Next → 2.2.4 Matrix calculus and automatic differentiation](04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation)**
>
> [← Previous · 2.2.2 Gradients and second-order changes](02-gradients-and-second-order-changes.md#gradients-and-second-order-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2-3)

<!-- learning-navigation: end 2.2.3 top -->

</details>

<a id="lesson-2-2-3-part-1"></a>

<p class="lesson-band"><strong>Section 2.2.3 / Steps 1–3 · Integrals as accumulated amounts</strong></p>

<a id="lesson-2-2-3-step-1"></a>

## 1. Introduction: build intuition

Imagine watching a slope flatten as you roll from q = 0.25 to q = 0.5. How much error disappears over that whole interval? You’ll recover the total change from the slopes.

<a id="lesson-2-2-3-step-2"></a>

## 2. What it is and why it matters

A definite integral accumulates local change over an interval. Here integrating the loss derivative from the starting q to the ending q gives ending loss minus starting loss. A linear slope graph makes the signed area a triangle.

<a id="lesson-2-2-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a slope to understand a small change. For a large change, calculate the result again because the slope can vary.

Use integration for total change from a rate that varies. Multiplying the starting slope by the entire interval assumes the slope stays fixed. That would overstate the improvement in this example.

<a id="lesson-2-2-3-part-2"></a>

<p class="lesson-band"><strong>Section 2.2.3 / Steps 4–5 · Work it out · Use a signed change to connect two values of a function</strong></p>

<a id="lesson-2-2-3-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

At q = 0.25 the four-call loss slope is −0.5. By q = 0.5 it is zero. Both endpoints describe the same four synthetic observations, so the loss function stays fixed as you move along it. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If a quantity rises by one quarter going forward, what happens when you retrace the same interval backward?

**Worked reasoning.** The net change has the same size and the opposite sign.

The interval width is 0.25. The average of the endpoint slopes is (−0.5 + 0)/2 = −0.25 because the slope changes linearly. Multiply width by average slope to get −0.0625. Check directly: 0.25 − 0.3125 = −0.0625.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    area = (0.5 - q) * (slope(q, y) + slope(0.5, y)) / 2
    assert np.isclose(area, squared_loss(0.5, y) - squared_loss(q, y))
    print("2.2.3 accumulated loss change:", area)

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How much probability lies below a threshold? A uniform variable on [0,2] has constant density one half per unit. The probability from zero to one is the area of a rectangle of width one and height one half, which is one half. A density can exceed one if its total area is one. A density value is not a probability at a single point for a continuous variable.

An indefinite integral gives an antiderivative plus an arbitrary constant. Integrating x gives x squared divided by two plus C. A definite integral subtracts the antiderivative at the lower boundary from its value at the upper boundary. Expectation multiplies each possible value by its density and accumulates the products. For this uniform variable, integrating x/2 from zero to two gives one. Numerical quadrature estimates areas by dividing the domain into pieces and controlling approximation error.

![Uniform support 0 to 2. Density = 0.5 per unit. Width 1 x height 0.5. Probability below 1 = 0.5.](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.3.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.3.py`.

```python
from scipy.integrate import quad
probability, error = quad(lambda x: .5, 0, 1)
expectation, _ = quad(lambda x: x * .5, 0, 2)
print(round(probability, 6), round(expectation, 6))
assert abs(probability - .5) < 1e-12
assert abs(expectation - 1) < 1e-12
```

Expected output

```text
0.5 1.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.2.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>probability</code> | <code>0.5</code> |
| Line 2 · <code>error</code> | <code>5.55112e-15</code> |
| Line 3 · <code>expectation</code> | <code>1</code> |
| Terminal · final line | <code>0.5 1.0</code> |

</details>

<a id="lesson-2-2-3-part-3"></a>

<p class="lesson-band"><strong>Section 2.2.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

The integral summarizes a change in an illustrative training objective. It is not a new held-out score or a claim that the deployed classifier improved by that amount. The code checks the integral against directly evaluated losses. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

There is no integration step in a prediction request. A valid 1/email response still displays 33.0%. The bridge is explanatory: the same data and same function must be used at both ends of a comparison. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A definite integral accumulates local change over an interval.

**Check your understanding.** Why is the area negative even though the loss is never negative?

**Try it.** Compute the signed change if you move back from 0.5 to 0.25.

[Check the shared-project answers](../shared-project-answers.md#answer-2-2-3)

<a id="quiz-2-2-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use uniform density .25 on [0,4]. Find probability below one and the expected value. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.3.md) · [Fresh retry](practice/2.2.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can use a signed change to connect two values of a function** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.2.4 · Matrix Calculus](04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation). There you will calculate one row’s contribution to a squared-error gradient.

<!-- learning-navigation: start 2.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 10 of 21 in this chapter**
> 📍 Course step 35 of 579 · Current lesson 2.2.3
>
> **[Next → 2.2.4 Matrix calculus and automatic differentiation](04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation)**
>
> [← Previous · 2.2.2 Gradients and second-order changes](02-gradients-and-second-order-changes.md#gradients-and-second-order-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2-3)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.3.png)

<!-- learning-navigation: end 2.2.3 bottom -->
