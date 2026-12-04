<!-- node-id: 2.3.1; role: section -->
# Minima, convexity and existence

**By the end of this unit, you can choose the lowest-loss prediction from the values a problem permits.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.3 Optimization Foundations](README.md#optimization-choose-a-setting-by-a-declared-objective) → 2.3.1 Optimization Problems

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.3 · Optimization: choose a setting by a declared objective](README.md#optimization-choose-a-setting-by-a-declared-objective) → 2.3.1 · Optimization Problems. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.3 · Optimization Foundations](README.md#optimization-choose-a-setting-by-a-declared-objective) introduces how to choose a guess by comparing its training loss with another candidate’s.

**Before you start.** A loss is a numerical measure of error. Optimization searches the allowed choices for a smaller loss. [Revisit 2.2 · Calculus](../02-calculus/README.md#calculus-measure-how-a-small-change-matters).

<!-- unit-reading-map -->

**In this unit**

[1. Minima, convexity and existence](#lesson-2-3-1-part-1) · [2. Work it out · Choose the lowest-loss prediction from the values a problem permits](#lesson-2-3-1-part-2) · [3. From the saved model to the browser](#lesson-2-3-1-part-3) · [Practice and answers](#lesson-2-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 14 of 21 in this chapter**
> 📍 Course step 39 of 579 · Current lesson 2.3.1
>
> **[Next → 2.3.2 Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates)**
>
> [← Previous · 2.3 Optimization: choose a setting by a declared objective](README.md#optimization-choose-a-setting-by-a-declared-objective)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-3-1)

<!-- learning-navigation: end 2.3.1 top -->

</details>

<a id="lesson-2-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 2.3.1 / Steps 1–3 · Minima, convexity and existence</strong></p>

<a id="lesson-2-3-1-step-1"></a>

## 1. Introduction: build intuition

A bowl has a lowest point, but an open interval can exclude the very point you are walking toward. You’ll distinguish finding a low value from proving a minimum exists.

<a id="lesson-2-3-1-step-2"></a>

## 2. What it is and why it matters

A global minimum is an allowed setting whose loss is no larger than any other allowed setting. A convex function lies below or on straight chords connecting pairs of points on its graph. The strictly curved quadratic here has one lowest point.

<a id="lesson-2-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare feasible choices using the same loss. A mathematical minimum cannot override a real constraint on an action.

Use convexity to reason about global optimality when its assumptions hold. On an open or unbounded set, a continuously decreasing loss may approach its best bound without attaining it. Always name the set of allowable values.

<a id="lesson-2-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 2.3.1 / Steps 4–5 · Work it out · Choose the lowest-loss prediction from the values a problem permits</strong></p>

<a id="lesson-2-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

All four outcomes give a bowl centered at 0.5. If you instead take only the first positive row, its squared loss falls toward zero as q approaches 1. Whether q=1 is allowed now matters. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For a single observed yes, moving the guess toward one reduces its squared error. Use this case to choose the lowest-loss prediction from the values a problem permits.

**Worked reasoning.** If the permitted range ends at 0.8, the best allowed guess stops at 0.8.

For all four calls complete the square: L(q)=(q−0.5)²+0.25. A square is nonnegative, so 0.25 is attainable at q=0.5. For the one-positive slice, (q−1)² can get arbitrarily close to zero on 0<q<1, but zero itself is unattainable there.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    print("2.3.1 minimum on closed interval:", y.mean(), squared_loss(y.mean(), y))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

When does a local improvement establish a global answer? A local minimizer beats all sufficiently nearby feasible points. A global minimizer beats every feasible point. A convex feasible set contains every segment between two members. A convex objective lies below or on straight chords joining points on its graph. For a convex objective on a convex set every local minimizer is global, but this statement does not promise a minimizer exists or is unique.

The function exp(-w) over the real line approaches zero as w grows but never reaches zero. Its infimum is zero and is unattained. The constant objective zero on [0,1] has every point as a minimizer. Strict convexity can give at most one minimizer. Continuity on a nonempty compact feasible set ensures attainment. For f(a,b)=a squared minus b squared, the origin is a saddle: moving along a raises the value and moving along b lowers it.

![exp(-w): w = 0,1,2,5. Values approach zero. Zero never reached. Infimum exists; minimizer absent.](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.3.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/03-optimization/examples/2.3.1.py`.

```python
import math
print([round(math.exp(-w), 6) for w in [0, 1, 2, 5]])
print([0 for w in [0., .5, 1.]])
saddle = lambda a, b: a*a - b*b
print(saddle(0, 0), saddle(1, 0), saddle(0, 1))
```

Expected output

```text
[1.0, 0.367879, 0.135335, 0.006738]
[0, 0, 0]
0 1 -1
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.3.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>[1.0, 0.367879, 0.135335, 0.006738]</code> |
| Terminal · final line | <code>0 1 -1</code> |

</details>

<a id="lesson-2-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 2.3.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Some training objectives have finite minimizers because of constraints or penalties. Check the particular objective before transferring this proof. A successful numerical fit is evidence about an implementation, not a proof of existence for all models. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A valid request yields a probability from the saved model. The extreme probabilities 0 and 1 are meaningful boundaries of the mathematical probability scale. The validation range of the contact count is a different constraint altogether. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A global minimum is an allowed setting whose loss is no larger than any other allowed setting.

**Check your understanding.** Which fact about a square proves the lower bound in the four-call example?

**Try it.** If q=1 is allowed for the one-positive case, give the minimizing q and loss.

[Check the shared-project answers](../shared-project-answers.md#answer-2-3-1)

<a id="quiz-2-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Evaluate the saddle at (2,0) and (0,2). Explain why zero gradient at the origin does not establish a minimum. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.3.1.md) · [Fresh retry](practice/2.3.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can choose the lowest-loss prediction from the values a problem permits** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.3.2 · Gradient-Based Methods](02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates). There you will apply one gradient update and check that it moves toward a lower loss.

<!-- learning-navigation: start 2.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 14 of 21 in this chapter**
> 📍 Course step 39 of 579 · Current lesson 2.3.1
>
> **[Next → 2.3.2 Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates)**
>
> [← Previous · 2.3 Optimization: choose a setting by a declared objective](README.md#optimization-choose-a-setting-by-a-declared-objective)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-3-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.1.png)

<!-- learning-navigation: end 2.3.1 bottom -->
