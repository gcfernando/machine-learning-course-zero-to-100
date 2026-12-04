<!-- node-id: 2.2.1; role: section -->
# Derivatives from nearby values
<!-- learning-navigation: start 2.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 8 of 21 in this chapter**
> 📍 Course step 33 of 579 · Current lesson 2.2.1
>
> **[Next → 2.2.2 Gradients and second-order changes](02-gradients-and-second-order-changes.md#gradients-and-second-order-changes)**
>
> [← Previous · 2.2 Calculus: measure how a small change matters](README.md#calculus-measure-how-a-small-change-matters)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-2-1)

<!-- learning-navigation: end 2.2.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

How steep is a squared-error curve? For f(w) = (w - 3) squared at w=5, compare f(5+h) and f(5-h). Subtract them and divide by 2h. With h=0.1, the losses are 4.41 and 3.61. Their difference 0.8 divided by 0.2 is four. Taking h toward zero defines the derivative when the limit exists. Continuity means nearby inputs approach the function's value. A continuous corner such as absolute value at zero can still lack a derivative.

The chain rule multiplies local sensitivities through a composition. The outside square has slope twice its input, and w-3 has slope one. Common rules are derivative of w to power k equals k times w to power k-1; derivative of exp(w) is exp(w); derivative of log(w) is 1/w for w positive. The sigmoid 1/(1+exp(-w)) has derivative s(1-s). These rules assume their stated domains and differentiability.

![w-h = 4.9: loss 3.61. w+h = 5.1: loss 4.41. Rise 0.8 / run 0.2. Slope = 4.](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.2.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/02-calculus/examples/2.2.1.py`.

```python
import math
w, h = 5., .1
loss = lambda value: (value - 3) ** 2
slope = (loss(w + h) - loss(w - h)) / (2 * h)
print(round(loss(w + h), 6), round(loss(w - h), 6), round(slope, 6))
s = 1 / (1 + math.exp(-w))
print(round(s * (1 - s), 6))
assert abs(slope - 2 * (w - 3)) < 1e-10
```

Expected output

```text
4.41 3.61 4.0
0.006648
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-2-1"></a>

## Practical quiz

> [!TIP]
> Use w=4 and h=.1. Compute both nearby losses and the finite difference. Explain which symbolic rule agrees. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.2.1.md) · [Fresh retry](practice/2.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 8 of 21 in this chapter**
> 📍 Course step 33 of 579 · Current lesson 2.2.1
>
> **[Next → 2.2.2 Gradients and second-order changes](02-gradients-and-second-order-changes.md#gradients-and-second-order-changes)**
>
> [← Previous · 2.2 Calculus: measure how a small change matters](README.md#calculus-measure-how-a-small-change-matters)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-2-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/02-calculus/figures/2.2.1.png)

<!-- learning-navigation: end 2.2.1 bottom -->
