<!-- node-id: 2.2.1; role: section -->
# Derivatives from nearby values

**By the end of this unit, you can use the sign of a derivative to choose a direction for improving one guess.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.2 Calculus](README.md#calculus-measure-how-a-small-change-matters) → 2.2.1 Single-Variable Calculus

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.2 · Calculus: measure how a small change matters](README.md#calculus-measure-how-a-small-change-matters) → 2.2.1 · Single-Variable Calculus. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.2 · Calculus](README.md#calculus-measure-how-a-small-change-matters) introduces how to compare the loss of two guesses for the same outcomes.

**Before you start.** A slope compares a change in output with the change in input that produced it. A derivative describes that slope very close to a given point. [Revisit 2.1 · Linear Algebra](../01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Derivatives from nearby values](#lesson-2-2-1-part-1) · [2. Work it out · Use the sign of a derivative to choose a direction for improving one guess](#lesson-2-2-1-part-2) · [3. From the saved model to the browser](#lesson-2-2-1-part-3) · [Practice and answers](#lesson-2-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 8 of 21 in this chapter**
> 📍 Course step 33 of 579 · Current lesson 2.2.1
>
> **[Next → 2.2.2 Gradients and second-order changes](02-gradients-and-second-order-changes.md#gradients-and-second-order-changes)**
>
> [← Previous · 2.2 Calculus: measure how a small change matters](README.md#calculus-measure-how-a-small-change-matters)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2-1)

<!-- learning-navigation: end 2.2.1 top -->

</details>

<a id="lesson-2-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 2.2.1 / Steps 1–3 · Derivatives from nearby values</strong></p>

<a id="lesson-2-2-1-step-1"></a>

## 1. Introduction: build intuition

A hiking path can still slope downhill even if your current altitude is above zero. The same distinction holds between an error and the slope of that error. You’ll calculate both at one guess.

<a id="lesson-2-2-1-step-2"></a>

## 2. What it is and why it matters

A derivative is the local change in an output per unit change in a continuous input. For four calls with two yes outcomes, the mean squared loss expands to L(q) = q² − q + 0.5. Its derivative is 2q − 1. L is error, and q is a probability.

<a id="lesson-2-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a slope to understand a small change. For a large change, calculate the result again because the slope can vary.

Use a derivative to choose a local direction for adjusting a parameter. A finite difference measures an average change over a stated interval. A slope at one point alone cannot describe arbitrary large changes.

<a id="lesson-2-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 2.2.1 / Steps 4–5 · Work it out · Use the sign of a derivative to choose a direction for improving one guess</strong></p>

<a id="lesson-2-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The loss is positive at q = 0.25, yet a small increase in q reduces it. A negative slope is meaningful even though squared errors cannot be negative. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If two zeros and two ones are represented by a single guess above one half, which direction helps?

**Worked reasoning.** Moving slightly toward one half lowers the mean squared error. The upward slope tells you to step down.

At q = 0.25 substitute into 2q − 1 to get −0.5. A small increase of 0.01 predicts roughly a 0.005 decrease in loss. The exact change includes the small quadratic term, yielding −0.0049. The program averages the per-row slopes 2(q − y).

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    print("2.2.1 local slope:", slope(q, y))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How steep is a squared-error curve? For f(w) = (w - 3) squared at w=5, compare f(5+h) and f(5-h). Subtract them and divide by 2h. With h=0.1, the losses are 4.41 and 3.61. Their difference 0.8 divided by 0.2 is four. Taking h toward zero defines the derivative when the limit exists. Continuity means nearby inputs approach the function's value. A continuous corner such as absolute value at zero can still lack a derivative.

The chain rule multiplies local sensitivities through a composition. The outside square has slope twice its input, and w-3 has slope one. Common rules are derivative of w to power k equals k times w to power k-1; derivative of exp(w) is exp(w); derivative of log(w) is 1/w for w positive. The sigmoid 1/(1+exp(-w)) has derivative s(1-s). These rules assume their stated domains and differentiability.

![w-h = 4.9: loss 3.61. w+h = 5.1: loss 4.41. Rise 0.8 / run 0.2. Slope = 4.](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.1.py`.

```python
import math
w, h = 5., .1
loss = lambda value: (value - 3) ** 2
slope = (loss(w + h) - loss(w - h)) / (2 * h)
print(round(loss(w + h), 6), round(loss(w - h), 6), round(slope, 6))
s = 1 / (1 + math.exp(-w))
print(round(s * (1 - s), 6))
assert abs(slope - 2 * (w - 3)) < 1e-10
```

Expected output

```text
4.41 3.61 4.0
0.006648
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>w</code> | <code>5</code> |
| Line 2 · <code>h</code> | <code>0.1</code> |
| Line 6 · <code>s</code> | <code>0.993307</code> |
| Terminal · final line | <code>0.006648</code> |

</details>

<a id="lesson-2-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 2.2.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Use slopes inside training. Optimizers for logistic regression use derivatives of their own objectives. The exercise’s derivative belongs to its constant-probability squared loss, so it must not be substituted into the real classifier as a new learned coefficient. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A phone/count probe changes an input to a frozen model. It does not update q. Comparing two API scores answers a finite input-sensitivity question, while this derivative describes an offline training loss. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A derivative is the local change in an output per unit change in a continuous input.

**Check your understanding.** At q = 0.25, does a slope of −0.5 mean the loss equals −0.5?

**Try it.** Find the derivative at q = 0.75. Which small adjustment would initially reduce the loss?

[Check the shared-project answers](../shared-project-answers.md#answer-2-2-1)

<a id="quiz-2-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use w=4 and h=.1. Compute both nearby losses and the finite difference. Explain which symbolic rule agrees. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.1.md) · [Fresh retry](practice/2.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can use the sign of a derivative to choose a direction for improving one guess** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.2.2 · Multivariable Calculus](02-gradients-and-second-order-changes.md#gradients-and-second-order-changes). There you will use a gradient to choose separate adjustments for two guesses.

<!-- learning-navigation: start 2.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 8 of 21 in this chapter**
> 📍 Course step 33 of 579 · Current lesson 2.2.1
>
> **[Next → 2.2.2 Gradients and second-order changes](02-gradients-and-second-order-changes.md#gradients-and-second-order-changes)**
>
> [← Previous · 2.2 Calculus: measure how a small change matters](README.md#calculus-measure-how-a-small-change-matters)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.1.png)

<!-- learning-navigation: end 2.2.1 bottom -->
