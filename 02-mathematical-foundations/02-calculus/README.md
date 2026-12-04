<!-- node-id: 2.2; role: topic -->
# Calculus: measure how a small change matters

**By the end of this unit, you can compare the loss of two guesses for the same outcomes.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → 2.2 Calculus

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → 2.2 · Calculus. [Full numbered map](../../docs/seven-step-coverage.md)

1. **2.2.1** [Derivatives from nearby values](01-derivatives-from-nearby-values.md#derivatives-from-nearby-values)
2. **2.2.2** [Gradients and second-order changes](02-gradients-and-second-order-changes.md#gradients-and-second-order-changes)
3. **2.2.3** [Integrals as accumulated amounts](03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts)
4. **2.2.4** [Matrix calculus and automatic differentiation](04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation)
5. **2.2.5** [Verify a derivative numerically](05-verify-a-derivative-numerically.md#verify-a-derivative-numerically)

**Build on the parent lesson.** [2 · Mathematical Foundations](../README.md#mathematical-foundations) introduces how to use a small table of outcomes to calculate the squared error of a probability guess.

**Before you start.** A slope compares a change in output with the change in input that produced it. A derivative describes that slope very close to a given point. [Revisit 2.1 · Linear Algebra](../01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Calculus: measure how a small change matters](#lesson-2-2-part-1) · [2. Work it out · Compare the loss of two guesses for the same outcomes](#lesson-2-2-part-2) · [3. From the saved model to the browser](#lesson-2-2-part-3) · [Practice and answers](#lesson-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 7 of 21 in this chapter**
> 📍 Course step 32 of 579 · Current lesson 2.2
>
> **[Next → 2.2.1 Derivatives from nearby values](01-derivatives-from-nearby-values.md#derivatives-from-nearby-values)**
>
> [← Previous · 2.1.4 Solve a small prediction system](../01-linear-algebra/04-solve-a-small-prediction-system.md#solve-a-small-prediction-system)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2)

<!-- learning-navigation: end 2.2 top -->

</details>

<a id="lesson-2-2-part-1"></a>

<p class="lesson-band"><strong>Topic 2.2 / Steps 1–3 · Calculus: measure how a small change matters</strong></p>

<a id="lesson-2-2-step-1"></a>

## 1. Introduction: build intuition

You have a dial for a constant probability guess. Turn it a little. Does the error improve? Calculus gives language for how much and in which direction change occurs.

<a id="lesson-2-2-step-2"></a>

## 2. What it is and why it matters

A loss assigns a numerical penalty to a prediction. Use the mean squared probability error on the four known outcomes. Let q be a candidate constant probability. We can examine this smooth training exercise even though recorded contact counts are whole numbers.

<a id="lesson-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a slope to understand a small change. For a large change, calculate the result again because the slope can vary.

Use calculus when you can vary a numerical setting smoothly. Use a finite comparison for distinct categories such as phone and email. Converting email into the number 1 does not create a meaningful halfway channel.

<a id="lesson-2-2-part-2"></a>

<p class="lesson-band"><strong>Topic 2.2 / Steps 4–5 · Work it out · Compare the loss of two guesses for the same outcomes</strong></p>

<a id="lesson-2-2-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

With two positive and two negative calls, guessing 0.25 has different consequences for yes and no. Averaging the guesses alone would hide their errors. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** With two zeros and two ones, how often does a constant zero miss by one?

**Worked reasoning.** Twice. Its average squared error is one half. Guessing one half makes each squared error one quarter.

For the two yes calls, (0.25 − 1)² = 0.5625 each. For the two no calls, (0.25 − 0)² = 0.0625 each. The four-call mean is 0.3125. Move the dial to 0.5 and every squared error becomes 0.25.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    q = 0.25
    print("2.2 loss at 0.25 and 0.5:", squared_loss(q, y), squared_loss(0.5, y))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How much does a packing cost change when your estimate moves? Suppose the desired time is three minutes and the current estimate is five. The error is two and its square is four. Moving the estimate to six gives error three and squared error nine. A derivative measures local sensitivity. At five, the derivative of (w - 3) squared is 2 times (5 - 3), which is four loss units per minute. A sufficiently small downward move should reduce the loss.

Calculus studies such changes and accumulation. Start with a table of nearby values, then a slope, then the symbolic rule. A derivative describes behavior near the current input. Large moves can behave differently. The code displays losses at four, five and six so you can compare the derivative's local message with actual values.

![Estimate 5 min. Target 3 min. Error 2 min; square 4. Local slope 4 loss/min.](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.py`.

```python
estimate = 5.
for value in [4., estimate, 6.]:
    print(value, (value - 3) ** 2)
print("local slope", 2 * (estimate - 3))
```

Expected output

```text
4.0 1.0
5.0 4.0
6.0 9.0
local slope 4.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

**Integration.** A density of 0.5 between zero and two has area one. The probability of landing between zero and one is the area of a rectangle one unit wide and 0.5 high, hence 0.5. Integration extends that calculation to varying heights.

**Hessians.** For a loss x² + 3y², the gradient is (2x,6y). Its derivative is the diagonal matrix with entries 2 and 6. The loss bends more steeply in the y direction, so the same step size can affect the two coordinates differently.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>estimate</code> | <code>5</code> |
| Terminal · final line | <code>local slope 4.0</code> |

</details>

<a id="lesson-2-2-part-3"></a>

<p class="lesson-band"><strong>Topic 2.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

This curve treats q as an adjustable training parameter. The deployed model’s score is computed with previously fitted parameters. The curve teaches optimization without changing any saved probability or threshold. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The user enters earlier contacts and channel, not q. Changing a trial q in the offline plot cannot change the app response. The form’s count remains a nonnegative integer. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A loss assigns a numerical penalty to a prediction.

**Check your understanding.** Why can we vary q by a tiny amount but cannot vary a recorded count by half a contact?

**Try it.** Calculate the four-call loss at q = 0 and compare it with q = 0.5.

[Check the shared-project answers](../shared-project-answers.md#answer-2-2)

<a id="quiz-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Set estimate to 4. Predict its squared error, local slope and whether moving down slightly helps. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.md) · [Fresh retry](practice/2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [2.2.1 Derivatives from nearby values](01-derivatives-from-nearby-values.md)
- [2.2.2 Gradients and second-order changes](02-gradients-and-second-order-changes.md)
- [2.2.3 Integrals as accumulated amounts](03-integrals-as-accumulated-amounts.md)
- [2.2.4 Matrix calculus and automatic differentiation](04-matrix-calculus-and-automatic-differentiation.md)
- [2.2.5 Verify a derivative numerically](05-verify-a-derivative-numerically.md)

**You’re ready to continue when you can compare the loss of two guesses for the same outcomes** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.2.1 · Single-Variable Calculus](01-derivatives-from-nearby-values.md#derivatives-from-nearby-values). There you will use the sign of a derivative to choose a direction for improving one guess.

<!-- learning-navigation: start 2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 7 of 21 in this chapter**
> 📍 Course step 32 of 579 · Current lesson 2.2
>
> **[Next → 2.2.1 Derivatives from nearby values](01-derivatives-from-nearby-values.md#derivatives-from-nearby-values)**
>
> [← Previous · 2.1.4 Solve a small prediction system](../01-linear-algebra/04-solve-a-small-prediction-system.md#solve-a-small-prediction-system)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.png)

<!-- learning-navigation: end 2.2 bottom -->
