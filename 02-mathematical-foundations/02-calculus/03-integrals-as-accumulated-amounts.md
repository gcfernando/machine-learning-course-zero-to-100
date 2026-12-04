<!-- node-id: 2.2.3; role: section -->
# Integrals as accumulated amounts
<!-- learning-navigation: start 2.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 10 of 21 in this chapter**
> 📍 Course step 35 of 579 · Current lesson 2.2.3
>
> **[Next → 2.2.4 Matrix calculus and automatic differentiation](04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation)**
>
> [← Previous · 2.2.2 Gradients and second-order changes](02-gradients-and-second-order-changes.md#gradients-and-second-order-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2-3)

<!-- learning-navigation: end 2.2.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

How much probability lies below a threshold? A uniform variable on [0,2] has constant density one half per unit. The probability from zero to one is the area of a rectangle of width one and height one half, which is one half. A density can exceed one if its total area is one. A density value is not a probability at a single point for a continuous variable.

An indefinite integral gives an antiderivative plus an arbitrary constant. Integrating x gives x squared divided by two plus C. A definite integral subtracts the antiderivative at the lower boundary from its value at the upper boundary. Expectation multiplies each possible value by its density and accumulates the products. For this uniform variable, integrating x/2 from zero to two gives one. Numerical quadrature estimates areas by dividing the domain into pieces and controlling approximation error.

![Uniform support 0 to 2. Density = 0.5 per unit. Width 1 x height 0.5. Probability below 1 = 0.5.](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.3.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.3.py`.

```python
from scipy.integrate import quad
probability, error = quad(lambda x: .5, 0, 1)
expectation, _ = quad(lambda x: x * .5, 0, 2)
print(round(probability, 6), round(expectation, 6))
assert abs(probability - .5) < 1e-12
assert abs(expectation - 1) < 1e-12
```

Expected output

```text
0.5 1.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-2-3"></a>

## Practical quiz

> [!TIP]
> Use uniform density .25 on [0,4]. Find probability below one and the expected value. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.3.md) · [Fresh retry](practice/2.2.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 10 of 21 in this chapter**
> 📍 Course step 35 of 579 · Current lesson 2.2.3
>
> **[Next → 2.2.4 Matrix calculus and automatic differentiation](04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation)**
>
> [← Previous · 2.2.2 Gradients and second-order changes](02-gradients-and-second-order-changes.md#gradients-and-second-order-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2-3)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.3.png)

<!-- learning-navigation: end 2.2.3 bottom -->
