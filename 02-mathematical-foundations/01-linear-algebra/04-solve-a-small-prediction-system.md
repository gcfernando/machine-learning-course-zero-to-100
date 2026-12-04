<!-- node-id: 2.1.4; role: section -->
# Solve a small prediction system
<!-- learning-navigation: start 2.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 6 of 21 in this chapter**
> 📍 Course step 31 of 579 · Current lesson 2.1.4
>
> **[Next → 2.2 Calculus: measure how a small change matters](../02-calculus/README.md#calculus-measure-how-a-small-change-matters)**
>
> [← Previous · 2.1.3 Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-1-4)

<!-- learning-navigation: end 2.1.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can one intercept and one rate explain three packing times? Inputs are one, two and three parcels, with times three, five and seven minutes. The design matrix has rows [1, parcels]. The first column allows an intercept. One plus twice each parcel count reproduces the times, so coefficients are [1, 2]. The array X has n rows and d columns, read as n observations and d features.

At a least-squares solution the residual is perpendicular to each column, giving X-transpose X beta = X-transpose y. Computing the inverse of X-transpose X requires full column rank and can worsen roundoff. Use a least-squares solver based on stable decompositions. Duplicating the parcel column makes two coefficients interchangeable. Their sum must be two; the minimum Euclidean norm choice splits that into one and one. A pseudoinverse also returns that minimum-norm solution. Covariance records how centered features move together. Embeddings represent items as vectors so distances can compare them; the distance meaning depends on the representation and scaling.

![Parcels 1,2,3. Minutes 3,5,7. Fit intercept + slope. Coefficients [1,2].](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.1.4.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/01-linear-algebra/examples/2.1.4.py`.

```python
import numpy as np
X = np.array([[1., 1.], [1., 2.], [1., 3.]])
y = np.array([3., 5., 7.])
beta, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
print(np.round(beta, 6).tolist(), rank)
duplicated = np.column_stack([X, X[:, 1]])
b, _, rank2, _ = np.linalg.lstsq(duplicated, y, rcond=None)
print(np.round(b, 6).tolist(), rank2)
assert np.allclose(b, np.linalg.pinv(duplicated) @ y)
assert np.allclose(X @ beta, y)
```

Expected output

```text
[1.0, 2.0] 2
[1.0, 1.0, 1.0] 2
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

**Pseudoinverses.** If two identical columns require w₁ + w₂ = 2, both (2,0) and (1,1) fit. The Moore–Penrose solution picks (1,1), which has the smallest Euclidean norm. Try a target of four: the minimum-norm answer becomes (2,2).

<a id="quiz-2-1-4"></a>

## Practical quiz

> [!TIP]
> Use times [4, 7, 10] for the same parcel counts. Find coefficients with and without the duplicated column. Explain the rank. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.1.4.md) · [Fresh retry](practice/2.1.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 6 of 21 in this chapter**
> 📍 Course step 31 of 579 · Current lesson 2.1.4
>
> **[Next → 2.2 Calculus: measure how a small change matters](../02-calculus/README.md#calculus-measure-how-a-small-change-matters)**
>
> [← Previous · 2.1.3 Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-1-4)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.4.png)

<!-- learning-navigation: end 2.1.4 bottom -->
