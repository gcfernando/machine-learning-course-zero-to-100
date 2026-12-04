<!-- node-id: 2.3; role: topic -->
# Optimization: choose a setting by a declared objective
<!-- learning-navigation: start 2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 13 of 21 in this chapter**
> 📍 Course step 38 of 579 · Current lesson 2.3
>
> **[Next → 2.3.1 Minima, convexity and existence](01-minima-convexity-and-existence.md#minima-convexity-and-existence)**
>
> [← Previous · 2.2.5 Verify a derivative numerically](../02-calculus/05-verify-a-derivative-numerically.md#verify-a-derivative-numerically)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-3)

<!-- learning-navigation: end 2.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which staffing estimate gives the smallest penalty? Suppose the desired value is three and the penalty is (w-3) squared. At w=1 the penalty is four; at two it is one; at three it is zero. The objective is the quantity you minimize. The decision variable is w. A constraint restricts its permitted values. Requiring w at most two makes two the best feasible choice here.

The optimum depends on the objective, units and allowed set. A numerically small training loss alone does not establish useful decisions on unseen inputs. State the problem before choosing an algorithm. In a project, fit an objective on training data and use separate development data for algorithm choices. The next lessons explain what a solver's progress can establish.

![Candidate w 1,2,3,4. Loss to target 3: 4,1,0,1. Feasible w <= 2. Best feasible w=2.](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.3.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/03-optimization/examples/2.3.py`.

```python
candidates = [1., 2., 3., 4.]
losses = [(w, (w-3)**2) for w in candidates]
print(losses)
feasible = [(w, value) for w, value in losses if w <= 2]
print(min(feasible, key=lambda pair: pair[1]))
```

Expected output

```text
[(1.0, 4.0), (2.0, 1.0), (3.0, 0.0), (4.0, 1.0)]
(2.0, 1.0)
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-3"></a>

## Practical quiz

> [!TIP]
> Change the desired value from three to four. Keep candidate values 1 through 4 and constraint w<=2. Which feasible setting wins and with what loss? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.3.md) · [Fresh retry](practice/2.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [2.3.1 Minima, convexity and existence](01-minima-convexity-and-existence.md)
- [2.3.2 Gradient steps and learning rates](02-gradient-steps-and-learning-rates.md)
- [2.3.3 Constraints and multipliers](03-constraints-and-multipliers.md)
- [2.3.4 Coordinate and proximal updates; when to stop](04-coordinate-and-proximal-updates-when-to-stop.md)
<!-- learning-navigation: start 2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 13 of 21 in this chapter**
> 📍 Course step 38 of 579 · Current lesson 2.3
>
> **[Next → 2.3.1 Minima, convexity and existence](01-minima-convexity-and-existence.md#minima-convexity-and-existence)**
>
> [← Previous · 2.2.5 Verify a derivative numerically](../02-calculus/05-verify-a-derivative-numerically.md#verify-a-derivative-numerically)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-3)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/03-optimization/figures/2.3.png)

<!-- learning-navigation: end 2.3 bottom -->
