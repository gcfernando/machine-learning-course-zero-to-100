<!-- node-id: 2.3.4; role: section -->
# Coordinate and proximal updates; when to stop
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

<a id="quiz-2-3-4"></a>

## Practical quiz

> [!TIP]
> Use b=[4,.25] and penalty 1. Find the proximal update and compare its objective with zero. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.3.4.md) · [Fresh retry](practice/2.3.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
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
