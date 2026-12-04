<!-- node-id: 2.5; role: topic -->
# Numerical computing: recognize finite precision
<!-- learning-navigation: start 2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 20 of 21 in this chapter**
> 📍 Course step 45 of 579 · Current lesson 2.5
>
> **[Next → 2.5.1 Check stability against a reference](01-check-stability-against-a-reference.md#check-stability-against-a-reference)**
>
> [← Previous · 2.4.1 Read information from a joint table](../04-information-theory/01-read-information-from-a-joint-table.md#read-information-from-a-joint-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-5)

<!-- learning-navigation: end 2.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

Why can a mathematically correct expression fail on a computer? Binary floating-point stores a finite number of significant bits and a bounded exponent. In float64, 0.1 plus 0.2 is close to .3 but the bit patterns can differ. Adding one to 1e16 can round back to 1e16. Exponentiating 1000 overflows float64, while exponentiating -1000 underflows toward zero.

Softmax converts scores into positive shares by exponentiating and dividing by their sum. Subtract the largest score before exponentiating. The common factor cancels, leaving the same mathematical probabilities with safer magnitudes. Log-sum-exp adds the largest score back after taking the log of the shifted exponential sum. Conditioning measures how sensitive the mathematical problem is to input perturbations; stability measures how faithfully an algorithm solves the stated problem. A stable algorithm cannot remove sensitivity inherent in an ill-conditioned problem.

![Scores [1000,1001]. Subtract max -> [-1,0]. Exponentiate and normalize. Probabilities [.268941,.731059].](../../assets/figures/02-mathematical-foundations/05-numerical-computing/figures/2.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.5.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/05-numerical-computing/examples/2.5.py`.

```python
import numpy as np
scores = np.array([1000., 1001.], dtype=np.float64)
shifted = scores - scores.max()
probability = np.exp(shifted)/np.exp(shifted).sum()
print(np.round(probability, 6).tolist())
print(.1 + .2 == .3, (1e16 + 1)-1e16)
assert np.isclose(probability.sum(), 1)
assert np.isfinite(probability).all()
```

Expected output

```text
[0.268941, 0.731059]
False 0.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-5"></a>

## Practical quiz

> [!TIP]
> Use scores [2000,2000]. Compute stable softmax and explain why the result remains finite. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.5.md) · [Fresh retry](practice/2.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [2.5.1 Check stability against a reference](01-check-stability-against-a-reference.md)
<!-- learning-navigation: start 2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 20 of 21 in this chapter**
> 📍 Course step 45 of 579 · Current lesson 2.5
>
> **[Next → 2.5.1 Check stability against a reference](01-check-stability-against-a-reference.md#check-stability-against-a-reference)**
>
> [← Previous · 2.4.1 Read information from a joint table](../04-information-theory/01-read-information-from-a-joint-table.md#read-information-from-a-joint-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-5)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/05-numerical-computing/figures/2.5.png)

<!-- learning-navigation: end 2.5 bottom -->
