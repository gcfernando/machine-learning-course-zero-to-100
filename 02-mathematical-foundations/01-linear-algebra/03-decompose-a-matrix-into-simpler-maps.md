<!-- node-id: 2.1.3; role: section -->
# Decompose a matrix into simpler maps
<!-- learning-navigation: start 2.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 5 of 21 in this chapter**
> 📍 Course step 30 of 579 · Current lesson 2.1.3
>
> **[Next → 2.1.4 Solve a small prediction system](04-solve-a-small-prediction-system.md#solve-a-small-prediction-system)**
>
> [← Previous · 2.1.2 Vector spaces and projections](02-vector-spaces-and-projections.md#vector-spaces-and-projections)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-1-3)

<!-- learning-navigation: end 2.1.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

What happens when a map stretches one direction more than another? The diagonal matrix with entries 3 and 1 stretches horizontal distance by three and leaves vertical distance unchanged. Its eigenvectors keep their directions, and its eigenvalues are the stretch factors. General square maps can require complex eigenvectors or lack a full eigenbasis. Singular value decomposition works for rectangular maps too. It writes A as U times a diagonal stretch S times V-transpose, with nonnegative stretches and orthonormal directions.

Keeping only the largest singular value yields a rank-one approximation. This is the least squared-error rank-one reconstruction. PCA applies this idea after centering feature columns. QR splits a matrix into orthonormal columns and an upper triangular factor. LU uses triangular factors with permutation when needed. Cholesky writes a symmetric positive definite matrix as L times L-transpose. Factorizations support solving systems without explicitly computing an inverse. Check reconstruction and residuals using a tolerance.

![Diagonal map [3,1]. Singular values 3 and 1. Keep first stretch. Approximation diagonal [3,0].](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.1.3.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/01-linear-algebra/examples/2.1.3.py`.

```python
import numpy as np
from scipy.linalg import lu
A = np.array([[3., 0.], [0., 1.]])
U, s, Vt = np.linalg.svd(A)
rank_one = np.outer(U[:, 0] * s[0], Vt[0])
print(s.tolist(), rank_one.tolist())
Q, R = np.linalg.qr(A)
P, L, upper = lu(A)
C = np.linalg.cholesky(A)
assert np.allclose(Q @ R, A)
assert np.allclose(P @ L @ upper, A)
assert np.allclose(C @ C.T, A)
print(np.linalg.eigvalsh(A).tolist())
```

Expected output

```text
[3.0, 1.0] [[3.0, 0.0], [0.0, 0.0]]
[1.0, 3.0]
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-1-3"></a>

## Practical quiz

> [!TIP]
> Replace the diagonal entries by 4 and 2. Report singular values, rank-one approximation and omitted squared error. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.1.3.md) · [Fresh retry](practice/2.1.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 5 of 21 in this chapter**
> 📍 Course step 30 of 579 · Current lesson 2.1.3
>
> **[Next → 2.1.4 Solve a small prediction system](04-solve-a-small-prediction-system.md#solve-a-small-prediction-system)**
>
> [← Previous · 2.1.2 Vector spaces and projections](02-vector-spaces-and-projections.md#vector-spaces-and-projections)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-1-3)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.3.png)

<!-- learning-navigation: end 2.1.3 bottom -->
