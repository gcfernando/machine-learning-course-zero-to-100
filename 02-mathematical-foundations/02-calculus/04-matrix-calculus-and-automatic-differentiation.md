<!-- node-id: 2.2.4; role: section -->
# Matrix calculus and automatic differentiation
<!-- learning-navigation: start 2.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 11 of 21 in this chapter**
> 📍 Course step 36 of 579 · Current lesson 2.2.4
>
> **[Next → 2.2.5 Verify a derivative numerically](05-verify-a-derivative-numerically.md#verify-a-derivative-numerically)**
>
> [← Previous · 2.2.3 Integrals as accumulated amounts](03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2-4)

<!-- learning-navigation: end 2.2.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

How can you check an entire gradient? For x=[1,2] and diagonal A=[2,3], x-transpose A x is 2 times 1 squared plus 3 times 2 squared, which is 14. The gradient is (A+A-transpose)x=[4,12]. The symmetry shortcut 2Ax applies when A is symmetric. For a linear form a-transpose x the gradient is a.

Forward automatic differentiation carries a value and its directional derivative through each operation. Reverse differentiation carries output sensitivity back to each intermediate. For z=x*x, forward mode with direction one carries dz=2x. Reverse mode starts with sensitivity one at z and sends x along each multiplication branch, giving 2x in total. Forward mode suits few input directions; reverse mode suits scalar losses with many inputs. Both apply chain rules to the executed program, with derivative conventions required at nondifferentiable operations.

![x = [1,2]. A = diagonal [2,3]. Quadratic value = 14. Gradient = [4,12].](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.4.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.4.py`.

```python
import numpy as np
x = np.array([1., 2.])
A = np.diag([2., 3.])
gradient = (A + A.T) @ x
print(float(x @ A @ x), gradient.tolist())
h = 1e-5
numeric = []
for i in range(len(x)):
    delta = np.zeros_like(x)
    delta[i] = h
    numeric.append(((x+delta) @ A @ (x+delta) - (x-delta) @ A @ (x-delta))/(2*h))
assert np.allclose(numeric, gradient, atol=1e-8)
print(np.round(numeric, 6).tolist())
```

Expected output

```text
14.0 [4.0, 12.0]
[4.0, 12.0]
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-2-4"></a>

## Practical quiz

> [!TIP]
> Set x=[2,1]. Compute the quadratic value and gradient, then verify both entries numerically. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.4.md) · [Fresh retry](practice/2.2.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 11 of 21 in this chapter**
> 📍 Course step 36 of 579 · Current lesson 2.2.4
>
> **[Next → 2.2.5 Verify a derivative numerically](05-verify-a-derivative-numerically.md#verify-a-derivative-numerically)**
>
> [← Previous · 2.2.3 Integrals as accumulated amounts](03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2-4)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.4.png)

<!-- learning-navigation: end 2.2.4 bottom -->
