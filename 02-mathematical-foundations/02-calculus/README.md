<!-- node-id: 2.2; role: topic -->
# Calculus: measure how a small change matters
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

<a id="quiz-2-2"></a>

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
