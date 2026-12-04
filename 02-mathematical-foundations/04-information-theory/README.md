<!-- node-id: 2.4; role: topic -->
# Information as surprise and uncertainty
<!-- learning-navigation: start 2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 18 of 21 in this chapter**
> 📍 Course step 43 of 579 · Current lesson 2.4
>
> **[Next → 2.4.1 Read information from a joint table](01-read-information-from-a-joint-table.md#read-information-from-a-joint-table)**
>
> [← Previous · 2.3.4 Coordinate and proximal updates; when to stop](../03-optimization/04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-4)

<!-- learning-navigation: end 2.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

How surprising is a fair coin result? Each side has probability one half. Its surprise in bits is minus log base two of one half, which equals one. Entropy is average surprise under a distribution. A certain outcome has entropy zero. A fair coin has entropy one bit. Cross-entropy averages surprise using a proposed distribution for the outcomes. If a fair coin is assigned probabilities [.75,.25], cross-entropy exceeds one bit.

KL divergence is cross-entropy minus the true entropy. It is nonnegative, direction-dependent and infinite if the proposed distribution assigns zero probability to a possible event. A term with true probability zero contributes zero by convention. Mutual information measures how much knowing one variable reduces uncertainty about another. A tree split's information gain is the parent's entropy minus the weighted average entropy after splitting. Specify logarithm units and the distribution used for averaging.

![True coin [.5,.5]. Proposed coin [.75,.25]. Entropy 1 bit. Cross-entropy 1.207519 bits.](../../assets/figures/02-mathematical-foundations/04-information-theory/figures/2.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.4.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/04-information-theory/examples/2.4.py`.

```python
import math
p = [.5, .5]
q = [.75, .25]
entropy = -sum(v*math.log2(v) for v in p if v)
cross = -sum(a*math.log2(b) for a,b in zip(p,q) if a)
print(round(entropy, 6), round(cross, 6), round(cross-entropy, 6))
```

Expected output

```text
1.0 1.207519 0.207519
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

**Applications in generative modeling.** For one observed token, assigning probability 1/2 costs one bit of negative log probability. Assigning 1/4 costs two bits. Averaging this loss over held-out tokens rewards models that assign higher probability to the actual observations.

<a id="quiz-2-4"></a>

## Practical quiz

> [!TIP]
> Set q=[.5,.5] for the same p. Calculate cross-entropy and KL divergence. Explain the equality. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.4.md) · [Fresh retry](practice/2.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [2.4.1 Read information from a joint table](01-read-information-from-a-joint-table.md)
<!-- learning-navigation: start 2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 18 of 21 in this chapter**
> 📍 Course step 43 of 579 · Current lesson 2.4
>
> **[Next → 2.4.1 Read information from a joint table](01-read-information-from-a-joint-table.md#read-information-from-a-joint-table)**
>
> [← Previous · 2.3.4 Coordinate and proximal updates; when to stop](../03-optimization/04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-4)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/04-information-theory/figures/2.4.png)

<!-- learning-navigation: end 2.4 bottom -->
