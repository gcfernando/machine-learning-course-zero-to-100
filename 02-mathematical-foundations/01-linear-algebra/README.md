<!-- node-id: 2.1; role: topic -->
# Linear algebra: calculate with ordered measurements
<!-- learning-navigation: start 2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 2 of 21 in this chapter**
> 📍 Course step 27 of 579 · Current lesson 2.1
>
> **[Next → 2.1.1 Vectors and matrices](01-vectors-and-matrices.md#vectors-and-matrices)**
>
> [← Previous · 2 Mathematical foundations](../README.md#mathematical-foundations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-1)

<!-- learning-navigation: end 2.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

How much do two delivery bags weigh together? Bag A contains 2 kg of books and 3 kg of food. Bag B contains 1 kg of books and 4 kg of food. Add books to books and food to food. The combined description is [3, 7] kg. An ordered list of measurements is a vector. Its positions must keep the same meaning when you combine records. In a model, a row of features is such a list.

A scalar is one number, such as a price of 2 currency units per kg. Multiplying every entry by two changes [3, 7] to [6, 14]. A matrix arranges several vectors into rows and columns. Later lessons use matrices to express many predictions at once. Begin with names and units before compact notation.

![Bag A [2, 3] kg. Bag B [1, 4] kg. Add matching fields. Combined [3, 7] kg.](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/01-linear-algebra/examples/2.1.py`.

```python
a = [2, 3]
b = [1, 4]
combined = [a[0] + b[0], a[1] + b[1]]
print(combined)
print([2 * value for value in combined])
```

Expected output

```text
[3, 7]
[6, 14]
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

**Determinants.** A diagonal transformation with factors two and three multiplies rectangle area by six. Its determinant is 6. Replacing the second factor by zero collapses the rectangle to a line, and the determinant is zero.

**Traces.** The trace sums diagonal entries. For a 2-by-2 covariance matrix with diagonal variances four and nine, the trace is 13, the total coordinate variance. Off-diagonal covariance does not enter that sum.

<a id="quiz-2-1"></a>

## Practical quiz

> [!TIP]
> Change bag B to [3, 2] kg. Produce the combined vector and its doubled values. Explain why adding the first bag's books to the second bag's food changes the question. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.1.md) · [Fresh retry](practice/2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [2.1.1 Vectors and matrices](01-vectors-and-matrices.md)
- [2.1.2 Vector spaces and projections](02-vector-spaces-and-projections.md)
- [2.1.3 Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md)
- [2.1.4 Solve a small prediction system](04-solve-a-small-prediction-system.md)
<!-- learning-navigation: start 2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 2 of 21 in this chapter**
> 📍 Course step 27 of 579 · Current lesson 2.1
>
> **[Next → 2.1.1 Vectors and matrices](01-vectors-and-matrices.md#vectors-and-matrices)**
>
> [← Previous · 2 Mathematical foundations](../README.md#mathematical-foundations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.png)

<!-- learning-navigation: end 2.1 bottom -->
