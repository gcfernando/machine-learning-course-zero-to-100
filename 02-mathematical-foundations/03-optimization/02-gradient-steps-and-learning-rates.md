<!-- node-id: 2.3.2; role: section -->
# Gradient steps and learning rates

**By the end of this unit, you can apply one gradient update and check that it moves toward a lower loss.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.3 Optimization Foundations](README.md#optimization-choose-a-setting-by-a-declared-objective) → 2.3.2 Gradient-Based Methods

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.3 · Optimization: choose a setting by a declared objective](README.md#optimization-choose-a-setting-by-a-declared-objective) → 2.3.2 · Gradient-Based Methods. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.3 · Optimization Foundations](README.md#optimization-choose-a-setting-by-a-declared-objective) introduces how to choose a guess by comparing its training loss with another candidate’s.

**Before you start.** A loss is a numerical measure of error. Optimization searches the allowed choices for a smaller loss. [Revisit 2.2 · Calculus](../02-calculus/README.md#calculus-measure-how-a-small-change-matters).

<!-- unit-reading-map -->

**In this unit**

[1. Gradient steps and learning rates](#lesson-2-3-2-part-1) · [2. Work it out · Apply one gradient update and check that it moves toward a lower loss](#lesson-2-3-2-part-2) · [3. From the saved model to the browser](#lesson-2-3-2-part-3) · [Practice and answers](#lesson-2-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 15 of 21 in this chapter**
> 📍 Course step 40 of 579 · Current lesson 2.3.2
>
> **[Next → 2.3.3 Constraints and multipliers](03-constraints-and-multipliers.md#constraints-and-multipliers)**
>
> [← Previous · 2.3.1 Minima, convexity and existence](01-minima-convexity-and-existence.md#minima-convexity-and-existence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-3-2)

<!-- learning-navigation: end 2.3.2 top -->

</details>

<a id="lesson-2-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 2.3.2 / Steps 1–3 · Gradient steps and learning rates</strong></p>

<a id="lesson-2-3-2-step-1"></a>

## 1. Introduction: build intuition

You have a downhill direction but still need to choose the length of your step. A huge step can cross the bottom of the bowl; a tiny one can make little progress.

<a id="lesson-2-3-2-step-2"></a>

## 2. What it is and why it matters

Gradient descent subtracts a positive multiple of the slope from the current setting. That multiple is the learning rate. With q measured as a probability, the update must still produce a valid probability for this exercise.

<a id="lesson-2-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare feasible choices using the same loss. A mathematical minimum cannot override a real constraint on an action.

Use repeated updates when a direct solution is impractical. Here the direct mean gives the answer and lets us check the update. A large learning rate or an unconstrained update can leave the permissible interval.

<a id="lesson-2-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 2.3.2 / Steps 4–5 · Work it out · Apply one gradient update and check that it moves toward a lower loss</strong></p>

<a id="lesson-2-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

At q=0.25 the four-call loss is 0.3125 and the slope is −0.5. The negative sign means increasing q slightly should reduce the loss. Adding the slope instead would move in the wrong direction. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose the slope is −0.4 and the step size is 0.1. Use this case to apply one gradient update and check that it moves toward a lower loss.

**Worked reasoning.** Subtract their product from the current guess. Subtracting −0.04 raises the guess by 0.04.

Choose a learning rate of 0.25. Calculate q_new = 0.25 − 0.25 × (−0.5) = 0.375. Substituting it into the loss gives 0.265625. This improvement is measured on the four teaching calls only.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    q_new = q - 0.25 * slope(q, y)
    print("2.3.2 after one step:", q_new, squared_loss(q_new, y))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How far should you move opposite the slope? For squared distance to three, start at w=0. The derivative is -6. With learning rate .25, subtract .25 times -6 to reach 1.5. The loss falls from nine to 2.25. Another step reaches 2.25 and loss .5625. A rate of 1.1 makes the distance grow because the error is multiplied by -1.2 each step.

Batch gradient descent uses all fitting rows each update. Stochastic descent uses one sampled row; mini-batches use a subset. Their gradients fluctuate, so seed the sampling and examine aggregate progress. Newton divides the derivative by curvature in one dimension. For this quadratic it jumps directly to three. BFGS approximates curvature using successive gradients, and L-BFGS stores a limited history. Nonconvex objectives, poor initialization and noisy curvature require safeguards such as line search and suitable stopping checks.

![Start w=0; slope -6. Rate 0.25. Update w=1.5. Loss falls 9 to 2.25.](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.3.2.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/03-optimization/examples/2.3.2.py`.

```python
w = 0.
rate = .25
for step in range(4):
    print(step, round(w, 6), round((w-3)**2, 6))
    w = w - rate * 2*(w-3)
newton = 0. - (2*(0.-3))/2
print("Newton", newton)
```

Expected output

```text
0 0.0 9.0
1 1.5 2.25
2 2.25 0.5625
3 2.625 0.140625
Newton 3.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>w</code> | <code>0</code> |
| Line 2 · <code>rate</code> | <code>0.25</code> |
| Line 6 · <code>newton</code> | <code>3</code> |
| Terminal · final line | <code>Newton 3.0</code> |

</details>

<a id="lesson-2-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 2.3.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

This hand update explains how a numerical training method can reduce a loss. The actual logistic regression uses the declared L-BFGS solver and its own objective. No learning rate from this exercise is installed in the serving artifact. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Two identical browser requests do not cause two training steps. The saved model must give the same unrounded response for both even when their arrival order changes. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Gradient descent subtracts a positive multiple of the slope from the current setting.

**Check your understanding.** Why does subtracting the slope here increase q?

**Try it.** Starting from 0.375, apply the same learning rate once more and check that you move toward 0.5.

[Check the shared-project answers](../shared-project-answers.md#answer-2-3-2)

<a id="quiz-2-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use rate .5. Predict the first update and subsequent loss. Then try 1.1 and explain its growing oscillations. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.3.2.md) · [Fresh retry](practice/2.3.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can apply one gradient update and check that it moves toward a lower loss** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.3.3 · Constrained Optimization](03-constraints-and-multipliers.md#constraints-and-multipliers). There you will locate an optimum when a bound restricts the allowed answer.

<!-- learning-navigation: start 2.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 15 of 21 in this chapter**
> 📍 Course step 40 of 579 · Current lesson 2.3.2
>
> **[Next → 2.3.3 Constraints and multipliers](03-constraints-and-multipliers.md#constraints-and-multipliers)**
>
> [← Previous · 2.3.1 Minima, convexity and existence](01-minima-convexity-and-existence.md#minima-convexity-and-existence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-3-2)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.2.png)

<!-- learning-navigation: end 2.3.2 bottom -->
