<!-- node-id: 8.2.3; role: section -->
# State the logarithm base and its domain
<!-- learning-navigation: start 8.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 10 of 31 in this chapter**
> 📍 Course step 145 of 579 · Current lesson 8.2.3
>
> **[Next → 8.2.4 Measure robust scaling with an explicit quartile rule](04-measure-robust-scaling-with-an-explicit-quartile-rule.md#measure-robust-scaling-with-an-explicit-quartile-rule)**
>
> [← Previous · 8.2.2 Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-3)

<!-- learning-navigation: end 8.2.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which operation produces zero,one,two,three from 1,10,100,1000? Base-ten log without an offset does. Adding one changes those values. Natural log of one plus x is called log1p and uses base e. Natural log1p at zero gives zero and is defined for x greater than negative one.

For counts or positive prices, a log can compress a long right tail and express multiplicative differences more gently. It need not make a distribution normal. Match base, offset and units across a figure and model. A model fitted to log targets needs inverse transformation and evaluation in original units when the project asks about currency errors; exponentiating a mean log prediction is not automatically an unbiased original-scale mean.

![Input query → 100. Fitting and representation → State the logarithm base and its domain. Checked result → 4.615.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-3.py) contains

```python
import math
query = 100
if query<=-1:
    raise ValueError("log1p needs x greater than -1")
print(round(math.log1p(query),3))
print(round(math.log10(query+1),3))
print(round(math.expm1(math.log1p(query)),6))
assert abs(math.expm1(math.log1p(query))-query)<1e-8
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-3.py
```

Expected output

```text
4.615
2.004
100.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Natural and base-ten logs differ. expm1 inverts log1p for this exact deterministic value; prediction bias is a separate question. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-2-3"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 10`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-3.md) · [Fresh retry](practice/8-2-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 10 of 31 in this chapter**
> 📍 Course step 145 of 579 · Current lesson 8.2.3
>
> **[Next → 8.2.4 Measure robust scaling with an explicit quartile rule](04-measure-robust-scaling-with-an-explicit-quartile-rule.md#measure-robust-scaling-with-an-explicit-quartile-rule)**
>
> [← Previous · 8.2.2 Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-3)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-3.png)

<!-- learning-navigation: end 8.2.3 bottom -->
