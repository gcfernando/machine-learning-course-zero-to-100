<!-- node-id: 2.4.1; role: section -->
# Read information from a joint table
<!-- learning-navigation: start 2.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 19 of 21 in this chapter**
> 📍 Course step 44 of 579 · Current lesson 2.4.1
>
> **[Next → 2.5 Numerical computing: recognize finite precision](../05-numerical-computing/README.md#numerical-computing-recognize-finite-precision)**
>
> [← Previous · 2.4 Information as surprise and uncertainty](README.md#information-as-surprise-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-4-1)

<!-- learning-navigation: end 2.4.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Does knowing the route reveal a delay? Four outcomes have equal probability .25: two routes crossed with delay yes/no. The joint entropy is two bits. Each route leaves a fair yes/no decision, so conditional delay entropy is one bit. Delay's own entropy is one bit. Their mutual information and the route split's information gain are zero. Independence explains why the route adds no information in this fixture.

Jensen–Shannon divergence averages KL from each distribution to their equal mixture. It is symmetric and finite for discrete distributions sharing the mixture's support. In bits it ranges from zero to one. Compare p=[1,0] with q=[0,1]. Their mixture is [.5,.5]. Each KL to that mixture is one bit, so JS is one bit, even though KL(p||q) is infinite. Joint entropy sums over every table cell; conditional entropy averages group entropies using their marginal probabilities.

![Four joint cells each .25. Joint entropy 2 bits. Delay given route 1 bit. Information gain 0 bits.](../../assets/figures/02-mathematical-foundations/04-information-theory/figures/2.4.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.4.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/04-information-theory/examples/2.4.1.py`.

```python
import math
H = lambda ps: -sum(p*math.log2(p) for p in ps if p)
joint = [[.25, .25], [.25, .25]]
route = [sum(row) for row in joint]
conditional = sum(r*H([v/r for v in row]) for r,row in zip(route,joint))
print(H([v for row in joint for v in row]), conditional, H([.5,.5])-conditional)
print("JS bits", H([.5,.5]) - .5*H([1.,0.]) - .5*H([0.,1.]))
```

Expected output

```text
2.0 1.0 0.0
JS bits 1.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

<a id="quiz-2-4-1"></a>

## Practical quiz

> [!TIP]
> Replace the joint table by [[.5,0],[0,.5]]. Compute joint entropy, conditional delay entropy and mutual information. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.4.1.md) · [Fresh retry](practice/2.4.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 2.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 19 of 21 in this chapter**
> 📍 Course step 44 of 579 · Current lesson 2.4.1
>
> **[Next → 2.5 Numerical computing: recognize finite precision](../05-numerical-computing/README.md#numerical-computing-recognize-finite-precision)**
>
> [← Previous · 2.4 Information as surprise and uncertainty](README.md#information-as-surprise-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-4-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/04-information-theory/figures/2.4.1.png)

<!-- learning-navigation: end 2.4.1 bottom -->
