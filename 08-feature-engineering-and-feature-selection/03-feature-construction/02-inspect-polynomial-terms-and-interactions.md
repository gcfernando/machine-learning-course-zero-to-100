<!-- node-id: 8.3.2; role: section -->
# Inspect polynomial terms and interactions
<!-- learning-navigation: start 8.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 17 of 31 in this chapter**
> 📍 Course step 152 of 579 · Current lesson 8.3.2
>
> **[Next → 8.3.3 Give domain features units and a cutoff](03-give-domain-features-units-and-a-cutoff.md#give-domain-features-units-and-a-cutoff)**
>
> [← Previous · 8.3.1 Declare bin edges and boundary inclusion](01-declare-bin-edges-and-boundary-inclusion.md#declare-bin-edges-and-boundary-inclusion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-3-2)

<!-- learning-navigation: end 8.3.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How can a linear prediction use a curved representation? For input two, squared and cubed values are four and eight. For two inputs x1 and x2, degree two adds their squares and product. For [2,3], these are [2,3,4,6,9] when no bias column is included. A linear model on these columns can express curvature and interactions.

PolynomialFeatures expands the representation according to a declared degree. Feature counts grow quickly with inputs and degree. The product term assumes joint effects that differ from separate contributions. Standardize and regularize within a pipeline where appropriate, and compare the degree on development data. If a separate model already has an intercept, including a constant bias feature can be redundant.

![Input query → [2,3]. Fitting and representation → Inspect polynomial terms and interactions. Checked result → [[2, 3, 4, 6, 9]].](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-3-2.py) contains

```python
from sklearn.preprocessing import PolynomialFeatures
query = [2,3]
poly=PolynomialFeatures(degree=2,include_bias=False).fit([[1,1]])
row=poly.transform([query])
print(poly.get_feature_names_out(["items","weight"]).tolist())
print(row.astype(int).tolist())
assert row.shape==(1,5)
```

Run

```text
python 08-feature-engineering-and-feature-selection/03-feature-construction/examples/8-3-2.py
```

Expected output

```text
['items', 'weight', 'items^2', 'items weight', 'weight^2']
[[2, 3, 4, 6, 9]]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The output order must travel with the model. The product column is an interaction, not an extra raw observation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-3-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [3,4]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-3-2.md) · [Fresh retry](practice/8-3-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 17 of 31 in this chapter**
> 📍 Course step 152 of 579 · Current lesson 8.3.2
>
> **[Next → 8.3.3 Give domain features units and a cutoff](03-give-domain-features-units-and-a-cutoff.md#give-domain-features-units-and-a-cutoff)**
>
> [← Previous · 8.3.1 Declare bin edges and boundary inclusion](01-declare-bin-edges-and-boundary-inclusion.md#declare-bin-edges-and-boundary-inclusion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-3-2)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-2.png)

<!-- learning-navigation: end 8.3.2 bottom -->
