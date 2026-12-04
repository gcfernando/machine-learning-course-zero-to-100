<!-- node-id: 2.3; role: topic -->
# Optimization: choose a setting by a declared objective

**By the end of this unit, you can choose a guess by comparing its training loss with another candidate’s.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → 2.3 Optimization Foundations

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → 2.3 · Optimization Foundations. [Full numbered map](../../docs/seven-step-coverage.md)

1. **2.3.1** [Minima, convexity and existence](01-minima-convexity-and-existence.md#minima-convexity-and-existence)
2. **2.3.2** [Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates)
3. **2.3.3** [Constraints and multipliers](03-constraints-and-multipliers.md#constraints-and-multipliers)
4. **2.3.4** [Coordinate and proximal updates; when to stop](04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop)

**Build on the parent lesson.** [2 · Mathematical Foundations](../README.md#mathematical-foundations) introduces how to use a small table of outcomes to calculate the squared error of a probability guess.

**Before you start.** A loss is a numerical measure of error. Optimization searches the allowed choices for a smaller loss. [Revisit 2.2 · Calculus](../02-calculus/README.md#calculus-measure-how-a-small-change-matters).

<!-- unit-reading-map -->

**In this unit**

[1. Optimization: choose a setting by a declared objective](#lesson-2-3-part-1) · [2. Work it out · Choose a guess by comparing its training loss with another candidate’s](#lesson-2-3-part-2) · [3. From the saved model to the browser](#lesson-2-3-part-3) · [Practice and answers](#lesson-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 13 of 21 in this chapter**
> 📍 Course step 38 of 579 · Current lesson 2.3
>
> **[Next → 2.3.1 Minima, convexity and existence](01-minima-convexity-and-existence.md#minima-convexity-and-existence)**
>
> [← Previous · 2.2.5 Verify a derivative numerically](../02-calculus/05-verify-a-derivative-numerically.md#verify-a-derivative-numerically)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-3)

<!-- learning-navigation: end 2.3 top -->

</details>

<a id="lesson-2-3-part-1"></a>

<p class="lesson-band"><strong>Topic 2.3 / Steps 1–3 · Optimization: choose a setting by a declared objective</strong></p>

<a id="lesson-2-3-step-1"></a>

## 1. Introduction: build intuition

Suppose you can tell every caller just one number. Which number would you choose, and how would you decide it was better? You’ll choose a setting using an explicit objective.

<a id="lesson-2-3-step-2"></a>

## 2. What it is and why it matters

Optimization means finding a setting that best satisfies a stated criterion. Here the setting is constant probability q in [0,1] and the criterion is minimum average squared error on four training calls. An action policy would use its own criterion and costs.

<a id="lesson-2-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare feasible choices using the same loss. A mathematical minimum cannot override a real constraint on an action.

Optimize only after defining the target, allowed settings and data. A small grid is easy to inspect but can miss a good setting between grid points. An analytic solution is possible for this small squared-loss example.

<a id="lesson-2-3-part-2"></a>

<p class="lesson-band"><strong>Topic 2.3 / Steps 4–5 · Work it out · Choose a guess by comparing its training loss with another candidate’s</strong></p>

<a id="lesson-2-3-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The two positive and two negative outcomes pull the guess in opposite directions. A rule chosen just to match the first event would give q=1 and ignore the other three. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** At equal numbers of zeros and ones, would 0.2 and 0.8 give different total squared errors?

**Worked reasoning.** Exchanging the guesses swaps the two kinds of error. Their totals match.

Try q = 0.25, 0.5 and 0.75. Their mean squared errors are 0.3125, 0.25 and 0.3125. Among these candidates 0.5 wins. Expanding the formula gives L(q) = (q−0.5)² + 0.25, showing why that value is also best between the grid points.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    choices = [0.25, 0.50, 0.75]
    print("2.3 candidate and loss:", [(v, squared_loss(v, y)) for v in choices])

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

Which staffing estimate gives the smallest penalty? Suppose the desired value is three and the penalty is (w-3) squared. At w=1 the penalty is four; at two it is one; at three it is zero. The objective is the quantity you minimize. The decision variable is w. A constraint restricts its permitted values. Requiring w at most two makes two the best feasible choice here.

The optimum depends on the objective, units and allowed set. A numerically small training loss alone does not establish useful decisions on unseen inputs. State the problem before choosing an algorithm. In a project, fit an objective on training data and use separate development data for algorithm choices. The next lessons explain what a solver's progress can establish.

![Candidate w 1,2,3,4. Loss to target 3: 4,1,0,1. Feasible w <= 2. Best feasible w=2.](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.3.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/03-optimization/examples/2.3.py`.

```python
candidates = [1., 2., 3., 4.]
losses = [(w, (w-3)**2) for w in candidates]
print(losses)
feasible = [(w, value) for w, value in losses if w <= 2]
print(min(feasible, key=lambda pair: pair[1]))
```

Expected output

```text
[(1.0, 4.0), (2.0, 1.0), (3.0, 0.0), (4.0, 1.0)]
(2.0, 1.0)
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>candidates</code> | <code>[1, 2, 3, 4]</code> |
| Line 2 · <code>losses</code> | <code>[[1, 4], [2, 1], [3, 0], [4, 1]]</code> |
| Line 4 · <code>feasible</code> | <code>[[1, 4], [2, 1]]</code> |
| Terminal · final line | <code>(2.0, 1.0)</code> |

</details>

<a id="lesson-2-3-part-3"></a>

<p class="lesson-band"><strong>Topic 2.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

The actual project fits its classifier on training calls, calibrates later, then chooses a threshold using declared utility on the policy cohort. Fitting q and choosing an action threshold solve different problems. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A browser user chooses count and channel. Neither the probability nor the threshold is re-optimized for that user. The server applies the fixed rule and returns both estimate and action. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Optimization means finding a setting that best satisfies a stated criterion.

**Check your understanding.** Which object is varied in this exercise, the customer’s outcome or the constant guess?

**Try it.** Compare q=0.25 and q=0.75. Explain the tie using the data.

[Check the shared-project answers](../shared-project-answers.md#answer-2-3)

<a id="quiz-2-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change the desired value from three to four. Keep candidate values 1 through 4 and constraint w<=2. Which feasible setting wins and with what loss? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.3.md) · [Fresh retry](practice/2.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [2.3.1 Minima, convexity and existence](01-minima-convexity-and-existence.md)
- [2.3.2 Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md)
- [2.3.3 Constraints and multipliers](03-constraints-and-multipliers.md)
- [2.3.4 Coordinate and proximal updates; when to stop](04-coordinate-and-proximal-updates-when-to-stop.md)

**You’re ready to continue when you can choose a guess by comparing its training loss with another candidate’s** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.3.1 · Optimization Problems](01-minima-convexity-and-existence.md#minima-convexity-and-existence). There you will choose the lowest-loss prediction from the values a problem permits.

<!-- learning-navigation: start 2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 13 of 21 in this chapter**
> 📍 Course step 38 of 579 · Current lesson 2.3
>
> **[Next → 2.3.1 Minima, convexity and existence](01-minima-convexity-and-existence.md#minima-convexity-and-existence)**
>
> [← Previous · 2.2.5 Verify a derivative numerically](../02-calculus/05-verify-a-derivative-numerically.md#verify-a-derivative-numerically)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-3)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.png)

<!-- learning-navigation: end 2.3 bottom -->
