<!-- node-id: 2.5.1; role: section -->
# Check stability against a reference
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

<a id="quiz-2-5-1"></a>

## Practical quiz

> [!TIP]
> Change the answer perturbation to 2e-8, leaving both matrices fixed. Predict the approximate coefficient change for epsilon=1e-8. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.5.1.md) · [Fresh retry](practice/2.5.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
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
