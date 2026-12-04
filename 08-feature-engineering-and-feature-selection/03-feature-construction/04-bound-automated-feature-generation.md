<!-- node-id: 8.3.4; role: section -->
# Bound automated feature generation
<!-- learning-navigation: start 8.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 19 of 31 in this chapter**
> 📍 Course step 154 of 579 · Current lesson 8.3.4
>
> **[Next → 8.3.5 Check spline boundaries and historical windows](05-check-spline-boundaries-and-historical-windows.md#check-spline-boundaries-and-historical-windows)**
>
> [← Previous · 8.3.3 Give domain features units and a cutoff](03-give-domain-features-units-and-a-cutoff.md#give-domain-features-units-and-a-cutoff)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-3-4)

<!-- learning-navigation: end 8.3.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What does an automated feature generator actually automate? Deep feature synthesis composes aggregations and transformations over related tables, as in Featuretools. tsfresh produces time-series summaries. A pretrained embedding converts an input through a versioned learned representation. Each still needs valid identity, time and availability boundaries.

A small local substitute can enumerate sum, mean and count for a known history. For amounts two,four,six, the sum is twelve, mean four and count three. This example demonstrates the transformation contract without installing the larger tools. Choose generated features inside development folds. A library can generate many correlated, irrelevant or unavailable-at-prediction features and increase search cost.

![Input query → [2,4,6]. Fitting and representation → Bound automated feature generation. Checked result → {'count': 3, 'sum': 12, 'mean': 4.0}.](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-3-4.py) contains

```python
query = [2,4,6]
features={"count":len(query),"sum":sum(query),"mean":sum(query)/len(query) if query else None}
print(features)
assert features["count"]==len(query)
```

Run

```text
python 08-feature-engineering-and-feature-selection/03-feature-construction/examples/8-3-4.py
```

Expected output

```text
{'count': 3, 'sum': 12, 'mean': 4.0}
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Empty history has count zero and missing mean. The local summary is a bounded substitute for learning the input/output contract of larger feature tools. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-3-4"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [1,3,8]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-3-4.md) · [Fresh retry](practice/8-3-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 19 of 31 in this chapter**
> 📍 Course step 154 of 579 · Current lesson 8.3.4
>
> **[Next → 8.3.5 Check spline boundaries and historical windows](05-check-spline-boundaries-and-historical-windows.md#check-spline-boundaries-and-historical-windows)**
>
> [← Previous · 8.3.3 Give domain features units and a cutoff](03-give-domain-features-units-and-a-cutoff.md#give-domain-features-units-and-a-cutoff)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-3-4)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-4.png)

<!-- learning-navigation: end 8.3.4 bottom -->
