<!-- node-id: 2.5; role: topic -->
# Numerical computing: recognize finite precision

**By the end of this unit, you can test whether rounding a score changes a threshold decision.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → 2.5 Numerical Computing

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → 2.5 · Numerical Computing. [Full numbered map](../../docs/seven-step-coverage.md)

1. **2.5.1** [Check stability against a reference](01-check-stability-against-a-reference.md#check-stability-against-a-reference)

**Build on the parent lesson.** [2 · Mathematical Foundations](../README.md#mathematical-foundations) introduces how to use a small table of outcomes to calculate the squared error of a probability guess.

**Before you start.** A computer stores finite approximations to many numbers. A displayed decimal can hide a difference in the stored value. [Revisit 2.1 · Linear Algebra](../01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Numerical computing: recognize finite precision](#lesson-2-5-part-1) · [2. Work it out · Test whether rounding a score changes a threshold decision](#lesson-2-5-part-2) · [3. From the saved model to the browser](#lesson-2-5-part-3) · [Practice and answers](#lesson-2-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 20 of 21 in this chapter**
> 📍 Course step 45 of 579 · Current lesson 2.5
>
> **[Next → 2.5.1 Check stability against a reference](01-check-stability-against-a-reference.md#check-stability-against-a-reference)**
>
> [← Previous · 2.4.1 Read information from a joint table](../04-information-theory/01-read-information-from-a-joint-table.md#read-information-from-a-joint-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-5)

<!-- learning-navigation: end 2.5 top -->

</details>

<a id="lesson-2-5-part-1"></a>

<p class="lesson-band"><strong>Topic 2.5 / Steps 1–3 · Numerical computing: recognize finite precision</strong></p>

<a id="lesson-2-5-step-1"></a>

## 1. Introduction: build intuition

Your calculator shows more digits than the browser. Which number should the model use to make its decision? You’ll keep internal computation and human-readable display distinct.

<a id="lesson-2-5-step-2"></a>

## 2. What it is and why it matters

A floating-point number stores an approximation with finite precision. Rounding reduces the digits shown. A threshold comparison can change if someone rounds before comparing, especially when a value lies very near that threshold.

<a id="lesson-2-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small reference calculation to check rounding. Inspect actual field units as well when the discrepancy is much larger.

Round for display at the end. Use the actual numerical response for policy decisions and tolerance-based checks for independent numerical implementations. An exact identity check is appropriate for the same deterministic response in one runtime.

<a id="lesson-2-5-part-2"></a>

<p class="lesson-band"><strong>Topic 2.5 / Steps 4–5 · Work it out · Test whether rounding a score changes a threshold decision</strong></p>

<a id="lesson-2-5-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The two email calls have the same valid inputs, yielding about 0.3300667102. The browser has room for a concise percentage. A display of 33.0% cannot reconstruct every digit of the original score. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-2-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Take two scores just below and above the same cutoff. Use this case to test whether rounding a score changes a threshold decision.

**Worked reasoning.** They may print identically to one decimal place. Compare their original numerical values before rounding the display.

Use the full probability to compare with the stored threshold of 0.1, then multiply by 100 and round to one decimal place for the display. As a constructed boundary probe, 0.09996 rounds to 10.0% yet falls below 0.1. The order of operations matters.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    print("2.5 displayed estimate and action:", round(100 * probability, 1),
          probability >= model["threshold"])

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

Why can a mathematically correct expression fail on a computer? Binary floating-point stores a finite number of significant bits and a bounded exponent. In float64, 0.1 plus 0.2 is close to .3 but the bit patterns can differ. Adding one to 1e16 can round back to 1e16. Exponentiating 1000 overflows float64, while exponentiating -1000 underflows toward zero.

Softmax converts scores into positive shares by exponentiating and dividing by their sum. Subtract the largest score before exponentiating. The common factor cancels, leaving the same mathematical probabilities with safer magnitudes. Log-sum-exp adds the largest score back after taking the log of the shifted exponential sum. Conditioning measures how sensitive the mathematical problem is to input perturbations; stability measures how faithfully an algorithm solves the stated problem. A stable algorithm cannot remove sensitivity inherent in an ill-conditioned problem.

![Scores [1000,1001]. Subtract max -> [-1,0]. Exponentiate and normalize. Probabilities [.268941,.731059].](../../assets/figures/02-mathematical-foundations/05-numerical-computing/figures/2.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.5.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/05-numerical-computing/examples/2.5.py`.

```python
import numpy as np
scores = np.array([1000., 1001.], dtype=np.float64)
shifted = scores - scores.max()
probability = np.exp(shifted)/np.exp(shifted).sum()
print(np.round(probability, 6).tolist())
print(.1 + .2 == .3, (1e16 + 1)-1e16)
assert np.isclose(probability.sum(), 1)
assert np.isfinite(probability).all()
```

Expected output

```text
[0.268941, 0.731059]
False 0.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>scores</code> | <code>[1000, 1001]</code> |
| Line 3 · <code>shifted</code> | <code>[-1, 0]</code> |
| Line 4 · <code>probability</code> | <code>[0.268941, 0.731059]</code> |
| Terminal · final line | <code>False 0.0</code> |

</details>

<a id="lesson-2-5-part-3"></a>

<p class="lesson-band"><strong>Topic 2.5 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-5-step-6"></a>

## 6. Show how to apply the concept to a model

The export checker compares scikit-learn and saved numerical scoring within 10⁻¹² and checks decisions. Such tolerances apply to this controlled exercise. Do not copy a tolerance to another dataset without considering scale and consequences. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

The response contains both `probability_subscribed` and the Boolean `contact`. The browser formats the probability and displays the server’s action. It never recalculates the action from the rounded label. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A floating-point number stores an approximation with finite precision.

**Check your understanding.** Could two identical printed percentages correspond to different policy decisions?

**Try it.** Compare two constructed probabilities 0.09996 and 0.10004 at a threshold of 0.1, including their one-decimal percentage labels.

[Check the shared-project answers](../shared-project-answers.md#answer-2-5)

<a id="quiz-2-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use scores [2000,2000]. Compute stable softmax and explain why the result remains finite. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.5.md) · [Fresh retry](practice/2.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [2.5.1 Check stability against a reference](01-check-stability-against-a-reference.md)

**You’re ready to continue when you can test whether rounding a score changes a threshold decision** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.5.1 · Check Stability With a Reference Calculation](01-check-stability-against-a-reference.md#check-stability-against-a-reference). There you will distinguish a tiny mathematical probability from the rounded or limiting value a computer reports.

<!-- learning-navigation: start 2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 20 of 21 in this chapter**
> 📍 Course step 45 of 579 · Current lesson 2.5
>
> **[Next → 2.5.1 Check stability against a reference](01-check-stability-against-a-reference.md#check-stability-against-a-reference)**
>
> [← Previous · 2.4.1 Read information from a joint table](../04-information-theory/01-read-information-from-a-joint-table.md#read-information-from-a-joint-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-5)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/05-numerical-computing/figures/2.5.png)

<!-- learning-navigation: end 2.5 bottom -->
