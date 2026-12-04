<!-- node-id: 2.2.5; role: section -->
# Verify a derivative numerically
<!-- learning-navigation: start 2.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 12 of 21 in this chapter**
> 📍 Course step 37 of 579 · Current lesson 2.2.5
>
> **[Next → 2.3 Optimization: choose a setting by a declared objective](../03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective)**
>
> [← Previous · 2.2.4 Matrix calculus and automatic differentiation](04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2-5)

<!-- learning-navigation: end 2.2.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

Did the chain rule keep the factor from the input? A model predicts w times x with x=2, target y=3 and weight w=1. The prediction is two and error minus one. Squared error is one. Differentiating the square gives twice the error. Differentiating prediction with respect to w gives x. Multiplying gives -4. Omitting x would give -2.

A central finite difference compares the loss at w+h and w-h. The gradient has the same shape as the parameter. Check shapes before trusting numerical agreement because array broadcasting can hide mistakes. A large h approximates a wide interval; a tiny h subtracts nearly equal floating-point numbers and magnifies rounding. Compare several scales and use both relative and absolute tolerances. An accidental shape (1,1) gradient for a shape (1,) weight should be rejected even if its number looks right.

![w=1; x=2; target=3. Prediction 2; error -1. Loss 1. Gradient 2 x (-1) x 2 = -4.](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.5.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.5.py`.

```python
import numpy as np
w = np.array([1.])
x, y = 2., 3.
def loss(weight):
    return float((weight[0] * x - y)**2)
gradient = 2 * (w*x-y) * x
assert gradient.shape == w.shape
print(loss(w), gradient.tolist())
for h in [.1, 1e-4, 1e-8]:
    numeric = (loss(w+h)-loss(w-h))/(2*h)
    print(h, round(numeric, 6))
    assert np.isclose(numeric, gradient[0], rtol=1e-6, atol=1e-6)
```

Expected output

```text
1.0 [-4.0]
0.1 -4.0
0.0001 -4.0
1e-08 -4.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-2-5"></a>

## Practical quiz

> [!TIP]
> Change x to 3 while keeping w=1,y=3. Predict loss and gradient, then check all three finite differences. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.5.md) · [Fresh retry](practice/2.2.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 12 of 21 in this chapter**
> 📍 Course step 37 of 579 · Current lesson 2.2.5
>
> **[Next → 2.3 Optimization: choose a setting by a declared objective](../03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective)**
>
> [← Previous · 2.2.4 Matrix calculus and automatic differentiation](04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2-5)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.5.png)

<!-- learning-navigation: end 2.2.5 bottom -->
