<!-- node-id: 2.3.3; role: section -->
# Constraints and multipliers

**By the end of this unit, you can locate an optimum when a bound restricts the allowed answer.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.3 Optimization Foundations](README.md#optimization-choose-a-setting-by-a-declared-objective) → 2.3.3 Constrained Optimization

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.3 · Optimization: choose a setting by a declared objective](README.md#optimization-choose-a-setting-by-a-declared-objective) → 2.3.3 · Constrained Optimization. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.3 · Optimization Foundations](README.md#optimization-choose-a-setting-by-a-declared-objective) introduces how to choose a guess by comparing its training loss with another candidate’s.

**Before you start.** A loss is a numerical measure of error. Optimization searches the allowed choices for a smaller loss. [Revisit 2.2 · Calculus](../02-calculus/README.md#calculus-measure-how-a-small-change-matters).

<!-- unit-reading-map -->

**In this unit**

[1. Constraints and multipliers](#lesson-2-3-3-part-1) · [2. Work it out · Locate an optimum when a bound restricts the allowed answer](#lesson-2-3-3-part-2) · [3. From the saved model to the browser](#lesson-2-3-3-part-3) · [Practice and answers](#lesson-2-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 16 of 21 in this chapter**
> 📍 Course step 41 of 579 · Current lesson 2.3.3
>
> **[Next → 2.3.4 Coordinate and proximal updates; when to stop](04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop)**
>
> [← Previous · 2.3.2 Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-3-3)

<!-- learning-navigation: end 2.3.3 top -->

</details>

<a id="lesson-2-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 2.3.3 / Steps 1–3 · Constraints and multipliers</strong></p>

<a id="lesson-2-3-3-step-1"></a>

## 1. Introduction: build intuition

Imagine a teaching exercise where you may pick any constant probability up to 0.4. Your best unconstrained guess was 0.5. You’ll learn to recognize a solution at a boundary.

<a id="lesson-2-3-3-step-2"></a>

## 2. What it is and why it matters

A constraint restricts the allowed settings. A multiplier describes how the constraint can balance the objective’s slope at an optimum. Here the illustrative restriction is q−0.4 ≤ 0. It has no connection to the deployed action policy.

<a id="lesson-2-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare feasible choices using the same loss. A mathematical minimum cannot override a real constraint on an action.

Use a real constraint when the problem actually requires one. A bound on a probability parameter, a bound on a contact count and a decision threshold apply to different objects. Quietly interchanging them changes the task.

<a id="lesson-2-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 2.3.3 / Steps 4–5 · Work it out · Locate an optimum when a bound restricts the allowed answer</strong></p>

<a id="lesson-2-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The four calls alone favor q=0.5. That value is outside the constructed feasible region. Every feasible q below 0.4 can move a little higher and reduce this particular loss. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose one half minimizes the loss without limits. Use this case to locate an optimum when a bound restricts the allowed answer.

**Worked reasoning.** With a cap of 0.3 the best answer cannot reach one half. Raise the cap above one half and the original optimum becomes available.

On [0,0.4], take q=0.4. Its slope is 2×0.4−1=−0.2. The constraint q−0.4 has slope +1, so a multiplier of 0.2 gives −0.2 + 0.2×1 = 0. The bound is active and the multiplier is nonnegative. The program checks the boundary solution.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    cap = 0.4
    constrained = min(float(y.mean()), cap)
    multiplier = -slope(constrained, y)
    print("2.3.3 capped solution, multiplier:", constrained, round(multiplier, 6))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How do you allocate one unit of resource? Minimize x squared plus y squared subject to x+y=1. Sharing equally gives x=y=.5 and cost .5. Putting all resource into one coordinate costs one. The Lagrangian adds lambda times (x+y-1). Stationarity gives 2x+lambda=0 and 2y+lambda=0; together with the equality this yields lambda=-1.

For inequalities g(x)<=0, KKT combines primal feasibility, nonnegative inequality multipliers, stationarity and complementary slackness lambda*g(x)=0. An inactive constraint has zero multiplier under these conditions. Regularity assumptions are needed for necessity. With convex differentiable objective and convex inequality constraints and affine equalities, KKT can establish global optimality; appropriate constraint qualifications support existence of multipliers. Linear programming uses linear objectives/constraints. Quadratic programming uses a quadratic objective. The dual optimizes bounds over multipliers. Strong duality needs assumptions such as Slater's condition in standard convex settings.

![Constraint x+y=1. Equal allocation [.5,.5]. Objective .5. Stationarity residual [0,0].](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.3.3.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/03-optimization/examples/2.3.3.py`.

```python
x, y, multiplier = .5, .5, -1.
print(x+y, x*x+y*y)
print(2*x+multiplier, 2*y+multiplier)
assert abs(x+y-1) < 1e-12
assert abs(2*x+multiplier) < 1e-12
```

Expected output

```text
1.0 0.5
0.0 0.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>x</code> | <code>0.5</code> |
| Line 1 · <code>y</code> | <code>0.5</code> |
| Line 1 · <code>multiplier</code> | <code>-1</code> |
| Terminal · final line | <code>0.0 0.0</code> |

</details>

<a id="lesson-2-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 2.3.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

This capped constant is an offline illustration of constrained training. The approved pipeline imposes no such 0.4 cap. Adding one to the backend alone would break agreement between training and serving. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Validation legitimately rejects a negative contact count. That is a constraint on user input. The API still returns the approved probability for a valid request, with no new 40% ceiling. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A constraint restricts the allowed settings.

**Check your understanding.** What makes the cap active in this case?

**Try it.** Raise the illustrative cap from 0.4 to 0.6. Give the new optimum and say whether the cap has a nonzero multiplier.

[Check the shared-project answers](../shared-project-answers.md#answer-2-3-3)

<a id="quiz-2-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change total resource to two. Find equal allocation, objective and equality multiplier. Update the feasibility assertion too. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.3.3.md) · [Fresh retry](practice/2.3.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can locate an optimum when a bound restricts the allowed answer** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.3.4 · Coordinate, Proximal and Stopping Methods](04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop). There you will apply a soft threshold to a positive and a negative coefficient.

<!-- learning-navigation: start 2.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 16 of 21 in this chapter**
> 📍 Course step 41 of 579 · Current lesson 2.3.3
>
> **[Next → 2.3.4 Coordinate and proximal updates; when to stop](04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop)**
>
> [← Previous · 2.3.2 Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-3-3)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.3.png)

<!-- learning-navigation: end 2.3.3 bottom -->
