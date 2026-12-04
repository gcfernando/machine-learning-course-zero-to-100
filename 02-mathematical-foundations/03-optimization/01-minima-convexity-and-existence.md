<!-- node-id: 2.3.1; role: section -->
# Minima, convexity and existence
<!-- learning-navigation: start 2.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 14 of 21 in this chapter**
> 📍 Course step 39 of 579 · Current lesson 2.3.1
>
> **[Next → 2.3.2 Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates)**
>
> [← Previous · 2.3 Optimization: choose a setting by a declared objective](README.md#optimization-choose-a-setting-by-a-declared-objective)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-3-1)

<!-- learning-navigation: end 2.3.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

When does a local improvement establish a global answer? A local minimizer beats all sufficiently nearby feasible points. A global minimizer beats every feasible point. A convex feasible set contains every segment between two members. A convex objective lies below or on straight chords joining points on its graph. For a convex objective on a convex set every local minimizer is global, but this statement does not promise a minimizer exists or is unique.

The function exp(-w) over the real line approaches zero as w grows but never reaches zero. Its infimum is zero and is unattained. The constant objective zero on [0,1] has every point as a minimizer. Strict convexity can give at most one minimizer. Continuity on a nonempty compact feasible set ensures attainment. For f(a,b)=a squared minus b squared, the origin is a saddle: moving along a raises the value and moving along b lowers it.

![exp(-w): w = 0,1,2,5. Values approach zero. Zero never reached. Infimum exists; minimizer absent.](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.3.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/03-optimization/examples/2.3.1.py`.

```python
import math
print([round(math.exp(-w), 6) for w in [0, 1, 2, 5]])
print([0 for w in [0., .5, 1.]])
saddle = lambda a, b: a*a - b*b
print(saddle(0, 0), saddle(1, 0), saddle(0, 1))
```

Expected output

```text
[1.0, 0.367879, 0.135335, 0.006738]
[0, 0, 0]
0 1 -1
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-3-1"></a>

## Practical quiz

> [!TIP]
> Evaluate the saddle at (2,0) and (0,2). Explain why zero gradient at the origin does not establish a minimum. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.3.1.md) · [Fresh retry](practice/2.3.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 14 of 21 in this chapter**
> 📍 Course step 39 of 579 · Current lesson 2.3.1
>
> **[Next → 2.3.2 Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates)**
>
> [← Previous · 2.3 Optimization: choose a setting by a declared objective](README.md#optimization-choose-a-setting-by-a-declared-objective)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-3-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.1.png)

<!-- learning-navigation: end 2.3.1 bottom -->
