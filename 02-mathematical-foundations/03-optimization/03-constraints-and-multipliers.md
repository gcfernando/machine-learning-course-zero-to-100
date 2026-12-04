<!-- node-id: 2.3.3; role: section -->
# Constraints and multipliers
<!-- learning-navigation: start 2.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 16 of 21 in this chapter**
> 📍 Course step 41 of 579 · Current lesson 2.3.3
>
> **[Next → 2.3.4 Coordinate and proximal updates; when to stop](04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop)**
>
> [← Previous · 2.3.2 Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-3-3)

<!-- learning-navigation: end 2.3.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

How do you allocate one unit of resource? Minimize x squared plus y squared subject to x+y=1. Sharing equally gives x=y=.5 and cost .5. Putting all resource into one coordinate costs one. The Lagrangian adds lambda times (x+y-1). Stationarity gives 2x+lambda=0 and 2y+lambda=0; together with the equality this yields lambda=-1.

For inequalities g(x)<=0, KKT combines primal feasibility, nonnegative inequality multipliers, stationarity and complementary slackness lambda*g(x)=0. An inactive constraint has zero multiplier under these conditions. Regularity assumptions are needed for necessity. With convex differentiable objective and convex inequality constraints and affine equalities, KKT can establish global optimality; appropriate constraint qualifications support existence of multipliers. Linear programming uses linear objectives/constraints. Quadratic programming uses a quadratic objective. The dual optimizes bounds over multipliers. Strong duality needs assumptions such as Slater's condition in standard convex settings.

![Constraint x+y=1. Equal allocation [.5,.5]. Objective .5. Stationarity residual [0,0].](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.3.3.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/03-optimization/examples/2.3.3.py`.

```python
x, y, multiplier = .5, .5, -1.
print(x+y, x*x+y*y)
print(2*x+multiplier, 2*y+multiplier)
assert abs(x+y-1) < 1e-12
assert abs(2*x+multiplier) < 1e-12
```

Expected output

```text
1.0 0.5
0.0 0.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-3-3"></a>

## Practical quiz

> [!TIP]
> Change total resource to two. Find equal allocation, objective and equality multiplier. Update the feasibility assertion too. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.3.3.md) · [Fresh retry](practice/2.3.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 16 of 21 in this chapter**
> 📍 Course step 41 of 579 · Current lesson 2.3.3
>
> **[Next → 2.3.4 Coordinate and proximal updates; when to stop](04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop)**
>
> [← Previous · 2.3.2 Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-3-3)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.3.png)

<!-- learning-navigation: end 2.3.3 bottom -->
