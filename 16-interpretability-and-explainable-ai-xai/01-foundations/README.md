<!-- node-id: 16.1; role: topic -->
# State what an explanation is allowed to explain
<!-- learning-navigation: start 16.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 2 of 8 in this chapter**
> 📍 Course step 299 of 579 · Current lesson 16.1
>
> **[Next → 16.2 Read coefficients on the scale they were fitted](../02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted)**
>
> [← Previous · 16 Interpretability and explainable AI](../README.md#interpretability-and-explainable-ai)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-1)

<!-- learning-navigation: end 16.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Why did the model assign a score to this order? An explanation should name the model, output, input representation and scope. Intrinsically interpretable models expose their calculation directly, such as a small rule list or linear sum. A post-hoc method inspects an already fitted system through perturbations, gradients or an approximate surrogate. Interpretability and explainability have overlapping definitions; the practical question is what a user can reliably understand and verify.

A global explanation describes a model across a population. A local explanation describes one prediction. Model-specific methods exploit structure, such as tree paths; model-agnostic methods use the prediction interface. Explanations can help debug data leakage, assess behavior, communicate limits or investigate a scientific hypothesis. The explanation itself is not evidence that the prediction is correct or that a feature causes an outcome.

The declared score here is one point plus two points per item plus three for express service. An order with two items and express service gets one plus four plus three, or eight points. This is a fixed illustrative score, not a calibrated probability. Its local contributions are directly inspectable. The same coefficient formula gives a global description over its declared input domain.

![Input query — (2,1). Fitting and representation — State what an explanation is allowed to explain. Checked result — 8.](../../assets/figures/16-interpretability-and-explainable-ai-xai/01-foundations/figures/16-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-1.py) contains

```python
query = (2,1)
items,express=query
contributions=[1,2*items,3*express]
print(contributions)
print(sum(contributions))
assert express in [0,1]
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/01-foundations/examples/16-1.py
```

Expected output

```text
[1, 4, 3]
8
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

These are score points under a declared rule. The arithmetic explains the model output and does not establish a causal effect of changing service. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-16-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = (3,0)`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-1.md) · [Fresh retry](practice/16-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 16.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 2 of 8 in this chapter**
> 📍 Course step 299 of 579 · Current lesson 16.1
>
> **[Next → 16.2 Read coefficients on the scale they were fitted](../02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted)**
>
> [← Previous · 16 Interpretability and explainable AI](../README.md#interpretability-and-explainable-ai)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-1)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/01-foundations/figures/16-1.png)

<!-- learning-navigation: end 16.1 bottom -->
