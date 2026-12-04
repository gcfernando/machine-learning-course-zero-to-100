<!-- node-id: 2.1.1; role: section -->
# Vectors and matrices
<!-- learning-navigation: start 2.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 3 of 21 in this chapter**
> 📍 Course step 28 of 579 · Current lesson 2.1.1
>
> **[Next → 2.1.2 Vector spaces and projections](02-vector-spaces-and-projections.md#vector-spaces-and-projections)**
>
> [← Previous · 2.1 Linear algebra: calculate with ordered measurements](README.md#linear-algebra-calculate-with-ordered-measurements)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-1-1)

<!-- learning-navigation: end 2.1.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

How does a table turn counts into a cost? Two orders contain [2, 3] and [4, 1] items of two products. Prices are [5, 2] currency units per item. The first cost is 2 times 5 plus 3 times 2, which is 16. The second is 22. This multiply-and-add is a dot product. A vector length called L1 adds absolute entries. L2 takes the square root of their squared sum. L-infinity takes the largest absolute entry. These give different notions of distance.

Matrix multiplication combines rows of the left array with columns of the right array. The inner dimensions must agree. A transpose swaps rows and columns. A tensor is an array with any number of axes, including a scalar with none. Identity matrices leave vectors unchanged. Diagonal matrices scale coordinates independently. A symmetric matrix equals its transpose. Orthogonal matrices preserve Euclidean lengths. Positive definite means x-transpose A x is positive for every nonzero x; semidefinite permits zero. An inverse undoes a square full-rank map. A determinant of zero signals a singular square map. The trace sums its diagonal.

![Orders: [2,3], [4,1] items. Prices: [5,2] currency/item. Row dot price vector. Costs: [16,22] currency.](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.1.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/01-linear-algebra/examples/2.1.1.py`.

```python
import numpy as np
orders = np.array([[2., 3.], [4., 1.]])
prices = np.array([5., 2.])
print((orders @ prices).tolist())
print(np.linalg.norm(prices, 1), round(np.linalg.norm(prices), 6), np.linalg.norm(prices, np.inf))
print(orders.T.tolist())
print(round(np.linalg.det(orders)), np.trace(orders))
assert np.allclose(orders @ np.linalg.inv(orders), np.eye(2))
```

Expected output

```text
[16.0, 22.0]
7.0 5.385165 5.0
[[2.0, 4.0], [3.0, 1.0]]
-10 3.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-1-1"></a>

## Practical quiz

> [!TIP]
> Change prices to [2, 4]. Calculate both order costs by hand, run the script, and report the three price norms. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.1.1.md) · [Fresh retry](practice/2.1.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 3 of 21 in this chapter**
> 📍 Course step 28 of 579 · Current lesson 2.1.1
>
> **[Next → 2.1.2 Vector spaces and projections](02-vector-spaces-and-projections.md#vector-spaces-and-projections)**
>
> [← Previous · 2.1 Linear algebra: calculate with ordered measurements](README.md#linear-algebra-calculate-with-ordered-measurements)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-1-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.1.png)

<!-- learning-navigation: end 2.1.1 bottom -->
