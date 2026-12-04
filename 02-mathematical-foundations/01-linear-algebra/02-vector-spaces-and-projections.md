<!-- node-id: 2.1.2; role: section -->
# Vector spaces and projections
<!-- learning-navigation: start 2.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 4 of 21 in this chapter**
> 📍 Course step 29 of 579 · Current lesson 2.1.2
>
> **[Next → 2.1.3 Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps)**
>
> [← Previous · 2.1.1 Vectors and matrices](01-vectors-and-matrices.md#vectors-and-matrices)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-1-2)

<!-- learning-navigation: end 2.1.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can one movement direction reach every location on a floor? Steps [1, 0] and [0, 1] can reach [3, 2] by taking three of the first and two of the second. A linear combination multiplies directions by numbers and adds them. Their span is every reachable result. A basis is an independent set spanning the space. The floor has dimension two. If the second direction becomes [2, 0], both point along the same line and the rank drops to one.

A matrix's column space contains all its possible outputs. Its null space contains inputs sent to zero. Projection keeps the part of a vector lying in a chosen subspace. Project [3, 2] onto horizontal [1, 0] to get [3, 0]. The remaining [0, 2] is perpendicular, meaning their dot product is zero. Gram–Schmidt makes a perpendicular basis by subtracting each direction's projection on the earlier directions and normalizing what remains. A zero remainder reveals dependence.

![Vector [3,2]. Horizontal projection [3,0]. Perpendicular remainder [0,2]. Dot product of parts = 0.](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.1.2.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/01-linear-algebra/examples/2.1.2.py`.

```python
import numpy as np
v = np.array([3., 2.])
u = np.array([1., 0.])
projection = u * (u @ v) / (u @ u)
print(projection.tolist(), (v - projection).tolist())
A = np.array([[1., 2.], [0., 0.]])
print(np.linalg.matrix_rank(A), (A @ np.array([-2., 1.])).tolist())
assert np.isclose(projection @ (v - projection), 0)
```

Expected output

```text
[3.0, 0.0] [0.0, 2.0]
1 [0.0, 0.0]
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-1-2"></a>

## Practical quiz

> [!TIP]
> Project [4, 3] onto [0, 1]. Show the projection and remainder and verify perpendicularity. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.1.2.md) · [Fresh retry](practice/2.1.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 4 of 21 in this chapter**
> 📍 Course step 29 of 579 · Current lesson 2.1.2
>
> **[Next → 2.1.3 Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps)**
>
> [← Previous · 2.1.1 Vectors and matrices](01-vectors-and-matrices.md#vectors-and-matrices)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-1-2)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.2.png)

<!-- learning-navigation: end 2.1.2 bottom -->
