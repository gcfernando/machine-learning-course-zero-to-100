<!-- node-id: 2.5.1; role: section -->
# Check stability against a reference

**By the end of this unit, you can distinguish a tiny mathematical probability from the rounded or limiting value a computer reports.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.5 Numerical Computing](README.md#numerical-computing-recognize-finite-precision) → 2.5.1 Check Stability With a Reference Calculation

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.5 · Numerical computing: recognize finite precision](README.md#numerical-computing-recognize-finite-precision) → 2.5.1 · Check Stability With a Reference Calculation. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [2.5 · Numerical Computing](README.md#numerical-computing-recognize-finite-precision) introduces how to test whether rounding a score changes a threshold decision.

**Before you start.** A computer stores finite approximations to many numbers. A displayed decimal can hide a difference in the stored value. [Revisit 2.1 · Linear Algebra](../01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Check stability against a reference](#lesson-2-5-1-part-1) · [2. Work it out · Distinguish a tiny mathematical probability from the rounded or limiting value a computer reports](#lesson-2-5-1-part-2) · [3. From the saved model to the browser](#lesson-2-5-1-part-3) · [Practice and answers](#lesson-2-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 21 of 21 in this chapter**
> 📍 Course step 46 of 579 · Current lesson 2.5.1
>
> **[Next → 3 Probability and statistics](../../03-probability-and-statistics/README.md#probability-and-statistics)**
>
> [← Previous · 2.5 Numerical computing: recognize finite precision](README.md#numerical-computing-recognize-finite-precision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-5-1)

<!-- learning-navigation: end 2.5.1 top -->

</details>

<a id="lesson-2-5-1-part-1"></a>

<p class="lesson-band"><strong>Section 2.5.1 / Steps 1–3 · Check stability against a reference</strong></p>

<a id="lesson-2-5-1-step-1"></a>

## 1. Introduction: build intuition

A formula can be mathematically sound yet ask a computer to form a number too large to store. You’ll check an extreme-score probe without mistaking it for a row in the dataset.

<a id="lesson-2-5-1-step-2"></a>

## 2. What it is and why it matters

The sigmoid function converts a real score z into a value between zero and one using 1/(1+exp(−z)). The exponential function grows very quickly for large positive arguments. A stable implementation chooses an equivalent expression that avoids an unnecessarily large intermediate number.

<a id="lesson-2-5-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small reference calculation to check rounding. Inspect actual field units as well when the discrepancy is much larger.

Use a stable evaluation when model scores can vary widely. Compare simple reference points, expected bounds and monotonic order. Checking only one ordinary call will miss extreme-value failures.

<a id="lesson-2-5-1-part-2"></a>

<p class="lesson-band"><strong>Section 2.5.1 / Steps 4–5 · Work it out · Distinguish a tiny mathematical probability from the rounded or limiting value a computer reports</strong></p>

<a id="lesson-2-5-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The actual email score is moderate and its final calibrated probability is about 0.330067. The further values −1000, 0 and +1000 are constructed probes of the sigmoid function; they are neither observed counts nor API requests. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-2-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** As a logistic score becomes very negative, its probability approaches zero. Use this case to distinguish a tiny mathematical probability from the rounded or limiting value a computer reports.

**Worked reasoning.** A finite score still corresponds mathematically to a positive probability even when numerical output displays zero.

At z=0 the result is 1/(1+1)=0.5. For a negative z the service evaluates exp(z)/(1+exp(z)); the exponential is at most 1. For a nonnegative z it uses the usual form with exp(−z), also at most 1. The probes return 0.0, 0.5 and 1.0 at machine precision.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    for z in [-1000, 0, 1000]:
        print("2.5.1 sigmoid probe:", z, sigmoid(z))
    assert sigmoid(0) == 0.5 and 0 <= sigmoid(-1000) <= sigmoid(0) <= sigmoid(1000) <= 1

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How can you tell a solver is sensitive to small input errors? Two equations with rows [1,1] and [1,1+epsilon] become almost duplicates when epsilon is tiny. Their sum determines one direction well while their difference determines the other poorly. A tiny perturbation of the second answer can move both coefficients far. Compare coefficients and prediction residuals separately.

The code uses float64 and an SVD-based least-squares solver. It also compares shifted log-sum-exp against an 80-digit Decimal calculation on [1000,1001]. The naive float exponential overflows. Decimal supplies a high precision reference for this fixture, and an absolute tolerance of 1e-10 checks the log result. The condition number is a ratio of largest to smallest singular value. The output reports three significant digits because different numerical libraries can disagree in the last digits of an ill-conditioned calculation. Large values warn that input uncertainty may dominate coefficient accuracy. Declaring a tolerance requires considering units, input accuracy and the question being answered.

![Nearly duplicate rows. Answer error 1e-8. Condition number ~4e8. Coefficients move [1,1] to [0,2].](../../assets/figures/02-mathematical-foundations/05-numerical-computing/figures/2.5.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.5.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/05-numerical-computing/examples/2.5.1.py`.

```python
import numpy as np
from decimal import Decimal, localcontext
from scipy.special import logsumexp
scores = np.array([1000., 1001.], dtype=np.float64)
with np.errstate(over="ignore"):
    naive = np.log(np.exp(scores).sum())
with localcontext() as context:
    context.prec = 80
    reference = float((Decimal(1000).exp()+Decimal(1001).exp()).ln())
print(bool(np.isfinite(naive)), round(float(logsumexp(scores))-reference, 12))
for epsilon in [1., 1e-8]:
    A = np.array([[1.,1.],[1.,1.+epsilon]])
    y = A @ np.array([1.,1.])
    changed = y + np.array([0.,1e-8])
    beta = np.linalg.lstsq(A, changed, rcond=None)[0]
    print(format(np.linalg.cond(A), ".3g"), (np.round(beta, 6) + 0.0).tolist())
assert abs(float(logsumexp(scores))-reference) < 1e-10
```

Expected output

```text
False 0.0
6.85 [1.0, 1.0]
4e+08 [0.0, 2.0]
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>scores</code> | <code>[1000, 1001]</code> |
| Terminal · final line | <code>4e+08 [0.0, 2.0]</code> |

</details>

<a id="lesson-2-5-1-part-3"></a>

<p class="lesson-band"><strong>Section 2.5.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

This check covers the conversion used after calibration. It preserves the intended mathematical function and avoids a possible overflow. The approved model also has parity cases on ordinary and boundary input counts, so the stable branch can be checked in context. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Sending an invented raw score to the API would violate the schema. Run the internal numerical probe offline, then test a valid 1/email request through validation, saved preprocessing and formatting for the normal 33.0% display. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The sigmoid function converts a real score z into a value between zero and one using 1/(1+exp(−z)).

**Check your understanding.** Why does the negative-score branch calculate exp(z) instead of exp(−z)?

**Try it.** For z=−1000, give the limiting probability and distinguish it from the exact mathematical value.

[Check the shared-project answers](../shared-project-answers.md#answer-2-5-1)

<a id="quiz-2-5-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change the answer perturbation to 2e-8, leaving both matrices fixed. Predict the approximate coefficient change for epsilon=1e-8. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.5.1.md) · [Fresh retry](practice/2.5.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can distinguish a tiny mathematical probability from the rounded or limiting value a computer reports** on the closing exercise and explain how you checked your answer.

**Next unit.** [3 · Probability and Statistics](../../03-probability-and-statistics/README.md#probability-and-statistics). There you will distinguish a fraction observed in a few calls from a prediction for future calls.

<!-- learning-navigation: start 2.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 21 of 21 in this chapter**
> 📍 Course step 46 of 579 · Current lesson 2.5.1
>
> **[Next → 3 Probability and statistics](../../03-probability-and-statistics/README.md#probability-and-statistics)**
>
> [← Previous · 2.5 Numerical computing: recognize finite precision](README.md#numerical-computing-recognize-finite-precision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-5-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/05-numerical-computing/figures/2.5.1.png)

<!-- learning-navigation: end 2.5.1 bottom -->
