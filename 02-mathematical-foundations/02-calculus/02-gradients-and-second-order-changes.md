<!-- node-id: 2.2.2; role: section -->
# Gradients and second-order changes
<!-- learning-navigation: start 2.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 9 of 21 in this chapter**
> 📍 Course step 34 of 579 · Current lesson 2.2.2
>
> **[Next → 2.2.3 Integrals as accumulated amounts](03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts)**
>
> [← Previous · 2.2.1 Derivatives from nearby values](01-derivatives-from-nearby-values.md#derivatives-from-nearby-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2-2)

<!-- learning-navigation: end 2.2.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which of two settings should a model change? Let f(a,b)=a squared plus three b squared. At (1,2), the value is 13. Changing a while holding b fixed gives partial derivative 2a=2. Changing b while holding a fixed gives 6b=12. The gradient [2,12] collects both. Its dot product with a unit direction gives the directional derivative. For direction [1,0], the slope is two.

A Jacobian puts every output's first partial derivatives into rows. For outputs [a+b, a*b], it is [[1,1],[b,a]]. A Hessian is the matrix of second derivatives of a scalar output. Here it is diagonal [2,6]. Taylor's first-order approximation adds gradient dot step. The second-order approximation adds half step-transpose Hessian step. For this quadratic the second-order expression is exact. Backpropagation multiplies Jacobians in reverse computational order to propagate sensitivities from an output to parameters.

![f(1,2) = 13. Gradient [2,12]. Step [.1,-.1]. Linear 12; quadratic 12.04.](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.2.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.2.py`.

```python
import numpy as np
a, b = 1., 2.
g = np.array([2*a, 6*b])
H = np.diag([2., 6.])
step = np.array([.1, -.1])
base = a*a + 3*b*b
linear = base + g @ step
second = linear + .5 * step @ H @ step
actual = (a + step[0])**2 + 3*(b + step[1])**2
print(g.tolist(), round(linear, 6), round(second, 6), round(actual, 6))
assert np.isclose(second, actual)
```

Expected output

```text
[2.0, 12.0] 12.0 12.04 12.04
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-2-2"></a>

## Practical quiz

> [!TIP]
> Use step [.2,0]. Calculate first- and second-order predictions and the actual value. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.2.md) · [Fresh retry](practice/2.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 9 of 21 in this chapter**
> 📍 Course step 34 of 579 · Current lesson 2.2.2
>
> **[Next → 2.2.3 Integrals as accumulated amounts](03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts)**
>
> [← Previous · 2.2.1 Derivatives from nearby values](01-derivatives-from-nearby-values.md#derivatives-from-nearby-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2-2)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.2.png)

<!-- learning-navigation: end 2.2.2 bottom -->
