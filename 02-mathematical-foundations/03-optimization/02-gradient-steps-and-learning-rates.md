<!-- node-id: 2.3.2; role: section -->
# Gradient steps and learning rates
<!-- learning-navigation: start 2.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 15 of 21 in this chapter**
> 📍 Course step 40 of 579 · Current lesson 2.3.2
>
> **[Next → 2.3.3 Constraints and multipliers](03-constraints-and-multipliers.md#constraints-and-multipliers)**
>
> [← Previous · 2.3.1 Minima, convexity and existence](01-minima-convexity-and-existence.md#minima-convexity-and-existence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-3-2)

<!-- learning-navigation: end 2.3.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

How far should you move opposite the slope? For squared distance to three, start at w=0. The derivative is -6. With learning rate .25, subtract .25 times -6 to reach 1.5. The loss falls from nine to 2.25. Another step reaches 2.25 and loss .5625. A rate of 1.1 makes the distance grow because the error is multiplied by -1.2 each step.

Batch gradient descent uses all fitting rows each update. Stochastic descent uses one sampled row; mini-batches use a subset. Their gradients fluctuate, so seed the sampling and examine aggregate progress. Newton divides the derivative by curvature in one dimension. For this quadratic it jumps directly to three. BFGS approximates curvature using successive gradients, and L-BFGS stores a limited history. Nonconvex objectives, poor initialization and noisy curvature require safeguards such as line search and suitable stopping checks.

![Start w=0; slope -6. Rate 0.25. Update w=1.5. Loss falls 9 to 2.25.](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.3.2.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/03-optimization/examples/2.3.2.py`.

```python
w = 0.
rate = .25
for step in range(4):
    print(step, round(w, 6), round((w-3)**2, 6))
    w = w - rate * 2*(w-3)
newton = 0. - (2*(0.-3))/2
print("Newton", newton)
```

Expected output

```text
0 0.0 9.0
1 1.5 2.25
2 2.25 0.5625
3 2.625 0.140625
Newton 3.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-3-2"></a>

## Practical quiz

> [!TIP]
> Use rate .5. Predict the first update and subsequent loss. Then try 1.1 and explain its growing oscillations. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.3.2.md) · [Fresh retry](practice/2.3.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 15 of 21 in this chapter**
> 📍 Course step 40 of 579 · Current lesson 2.3.2
>
> **[Next → 2.3.3 Constraints and multipliers](03-constraints-and-multipliers.md#constraints-and-multipliers)**
>
> [← Previous · 2.3.1 Minima, convexity and existence](01-minima-convexity-and-existence.md#minima-convexity-and-existence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-3-2)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.2.png)

<!-- learning-navigation: end 2.3.2 bottom -->
