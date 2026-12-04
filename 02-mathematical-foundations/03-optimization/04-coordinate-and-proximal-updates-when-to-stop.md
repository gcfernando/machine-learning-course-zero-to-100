<!-- node-id: 2.3.4; role: section -->
# Coordinate and proximal updates; when to stop

**By the end of this unit, you can apply a soft threshold to a positive and a negative coefficient.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.3 Optimization Foundations](README.md#optimization-choose-a-setting-by-a-declared-objective) → 2.3.4 Coordinate, Proximal and Stopping Methods

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.3 · Optimization: choose a setting by a declared objective](README.md#optimization-choose-a-setting-by-a-declared-objective) → 2.3.4 · Coordinate, Proximal and Stopping Methods. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.3 · Optimization Foundations](README.md#optimization-choose-a-setting-by-a-declared-objective) introduces how to choose a guess by comparing its training loss with another candidate’s.

**Before you start.** A loss is a numerical measure of error. Optimization searches the allowed choices for a smaller loss. [Revisit 2.2 · Calculus](../02-calculus/README.md#calculus-measure-how-a-small-change-matters).

<!-- unit-reading-map -->

**In this unit**

[1. Coordinate and proximal updates; when to stop](#lesson-2-3-4-part-1) · [2. Work it out · Apply a soft threshold to a positive and a negative coefficient](#lesson-2-3-4-part-2) · [3. From the saved model to the browser](#lesson-2-3-4-part-3) · [Practice and answers](#lesson-2-3-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 17 of 21 in this chapter**
> 📍 Course step 42 of 579 · Current lesson 2.3.4
>
> **[Next → 2.4 Information as surprise and uncertainty](../04-information-theory/README.md#information-as-surprise-and-uncertainty)**
>
> [← Previous · 2.3.3 Constraints and multipliers](03-constraints-and-multipliers.md#constraints-and-multipliers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-3-4)

<!-- learning-navigation: end 2.3.4 top -->

</details>

<a id="lesson-2-3-4-part-1"></a>

<p class="lesson-band"><strong>Section 2.3.4 / Steps 1–3 · Coordinate and proximal updates; when to stop</strong></p>

<a id="lesson-2-3-4-step-1"></a>

## 1. Introduction: build intuition

Instead of adjusting two knobs at once, turn the email knob, leave it in place, then turn the phone knob. You’ll see why this can work and how a penalty changes the update.

<a id="lesson-2-3-4-step-2"></a>

## 2. What it is and why it matters

A coordinate update changes one parameter while holding the others fixed. A proximal update solves a local problem that includes a penalty directly. For a scalar with an absolute-value penalty, soft thresholding shrinks its magnitude toward zero by a specified amount, stopping at zero.

<a id="lesson-2-3-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare feasible choices using the same loss. A mathematical minimum cannot override a real constraint on an action.

Coordinate updates are convenient when individual directions are cheap to optimize. Correlated features can make progress slow. A change smaller than a tolerance is one stopping clue; also check the objective and a suitable optimality condition.

<a id="lesson-2-3-4-part-2"></a>

<p class="lesson-band"><strong>Section 2.3.4 / Steps 4–5 · Work it out · Apply a soft threshold to a positive and a negative coefficient</strong></p>

<a id="lesson-2-3-4-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The four-call channel design has nonoverlapping columns. Each channel has one yes and one no. In this special design changing the email dial cannot alter the phone residuals. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

![Mean squared error is 0.3125 at a guess of 0.25, falls to 0.265625 at 0.375 and reaches 0.25 at 0.5.](../../assets/figures/pre-call/four-call-loss.png)

The curve evaluates constant guesses on these four observed outcomes. The square marks the starting guess, the triangle shows one downhill update, and the circle marks the minimum. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-2-3-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Use a threshold of 0.1 on −0.4. Use this case to apply a soft threshold to a positive and a negative coefficient.

**Worked reasoning.** Remove 0.1 from its magnitude and restore its sign to get −0.3. An input smaller than 0.1 in magnitude becomes zero.

Begin at [0.25, 0.75] in email/phone order. Replacing the first with the email mean gives [0.5, 0.75]. Replacing the second with the phone mean gives [0.5, 0.5]. Separately, a soft threshold of 0.1 maps a positive proposed 0.5 to 0.4; this latter probe describes a penalty, not a third update of the unpenalized fit.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    trial = w.copy()
    for col in range(matrix.shape[1]):
        trial[col] = y[matrix[:, col] == 1].mean()
        print("2.3.4 one coordinate updated:", trial.tolist())
    print("2.3.4 soft threshold example:", round(max(trial[0] - 0.1, 0.0), 6))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How does a penalty make a coefficient exactly zero? For data vector b=[3,.5], minimize half the squared distance between w and b plus the sum of absolute coefficients. With penalty strength one, the solution is [2,0]. A proximal step first moves opposite the smooth gradient and then applies soft thresholding: subtract the threshold from a positive value, add it to a negative value, and send values inside the threshold to zero.

Coordinate descent updates one component at a time. For this separable objective it reaches the same solution in one sweep. Ordinary gradient descent on a smooth squared loss cannot itself create the absolute-value corner rule; subgradient descent on the full objective may oscillate near zero. Proximal gradient has convergence guarantees for convex objectives with Lipschitz smooth gradients when the step is appropriately bounded. Poor conditioning gives narrow valleys and slow or unstable progress. Check objective changes, gradient mapping, constraint residuals and an iteration budget. A tiny parameter change alone can reflect a tiny learning rate. Plot losses and investigate rising or nonfinite values.

![Data b=[3,.5]. Gradient step z=[3,.5]. Soft threshold by 1. Coefficients [2,0].](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.3.4.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/03-optimization/examples/2.3.4.py`.

```python
import numpy as np
b = np.array([3., .5])
penalty = 1.
w = np.zeros(2)
step = 1.
z = w - step*(w-b)
updated = np.sign(z)*np.maximum(np.abs(z)-step*penalty, 0)
def objective(v):
    return .5*np.sum((v-b)**2)+penalty*np.sum(np.abs(v))
print(updated.tolist(), float(objective(w)), float(objective(updated)))
assert np.allclose(updated, [2., 0.])
```

Expected output

```text
[2.0, 0.0] 4.625 2.625
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.3.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>b</code> | <code>[3, 0.5]</code> |
| Line 3 · <code>penalty</code> | <code>1</code> |
| Line 7 · <code>updated</code> | <code>[2, 0]</code> |
| Terminal · final line | <code>[2.0, 0.0] 4.625 2.625</code> |

</details>

<a id="lesson-2-3-4-part-3"></a>

<p class="lesson-band"><strong>Section 2.3.4 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-3-4-step-6"></a>

## 6. Show how to apply the concept to a model

The true four-call unpenalized minimum now has zero gradient in each coordinate. The real classifier uses a different parameterization and penalty. A method comparison would have to train each candidate on permitted rows and evaluate it on a common separate set. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-3-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The HTTP path never runs coordinate optimization. The saved coefficients define the result. Updating one after a request would silently change every future customer’s model version semantics. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-3-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A coordinate update changes one parameter while holding the others fixed.

**Check your understanding.** Why is one sweep sufficient for the two unpenalized dials in this particular design?

**Try it.** Apply a soft threshold of 0.1 to +0.06 and −0.25. Keep the signs when an output is nonzero.

[Check the shared-project answers](../shared-project-answers.md#answer-2-3-4)

<a id="quiz-2-3-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use b=[4,.25] and penalty 1. Find the proximal update and compare its objective with zero. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.3.4.md) · [Fresh retry](practice/2.3.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can apply a soft threshold to a positive and a negative coefficient** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.4 · Information Theory](../04-information-theory/README.md#information-as-surprise-and-uncertainty). There you will compare the information carried by likely and unlikely events.

<!-- learning-navigation: start 2.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 17 of 21 in this chapter**
> 📍 Course step 42 of 579 · Current lesson 2.3.4
>
> **[Next → 2.4 Information as surprise and uncertainty](../04-information-theory/README.md#information-as-surprise-and-uncertainty)**
>
> [← Previous · 2.3.3 Constraints and multipliers](03-constraints-and-multipliers.md#constraints-and-multipliers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-3-4)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.4.png)

<!-- learning-navigation: end 2.3.4 bottom -->
