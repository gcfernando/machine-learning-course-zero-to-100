<!-- node-id: 8.1.1; role: section -->
# Give an unordered category its own column
<!-- learning-navigation: start 8.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 3 of 31 in this chapter**
> 📍 Course step 138 of 579 · Current lesson 8.1.1
>
> **[Next → 8.1.2 Encode a true order explicitly](02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly)**
>
> [← Previous · 8.1 Turn category names into model inputs](README.md#turn-category-names-into-model-inputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-1-1)

<!-- learning-navigation: end 8.1.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How many indicators are active for a known category? Declare columns Red,Blue,Green. A Green row has zero in Red and Blue and one in Green. The sum is one. An unknown Purple maps to all zeros under the chosen ignore policy. Preserve that policy after fitting.

With an intercept in an unregularized linear model, retaining all indicators creates a linear dependency because they sum to one. Dropping one reference column removes that particular dependency. Regularized models can use all columns, and dropping changes the symmetry of the penalty. Large vocabularies create many sparse columns. Consider rare grouping or another encoding, selected on development data. One-hot encoding does not decide which category is more useful.

![Input query → "Green". Fitting and representation → Give an unordered category its own column. Checked result → [0, 0, 1].](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-1-1.py) contains

```python
from sklearn.preprocessing import OneHotEncoder
query = "Green"
encoder=OneHotEncoder(categories=[["Red","Blue","Green"]],handle_unknown="ignore",sparse_output=False)
encoder.fit([["Red"],["Blue"],["Green"]])
row=encoder.transform([[query]])[0]
assert len(row)==3 and row.sum() in [0,1]
print(row.astype(int).tolist())
print(int(row.sum()))
```

Run

```text
python 08-feature-engineering-and-feature-selection/01-categorical-encoding/examples/8-1-1.py
```

Expected output

```text
[0, 0, 1]
1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Known categories activate one indicator. Unknown values activate none under this declared policy. A reference-category drop changes interpretation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-1-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "Red"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-1-1.md) · [Fresh retry](practice/8-1-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 3 of 31 in this chapter**
> 📍 Course step 138 of 579 · Current lesson 8.1.1
>
> **[Next → 8.1.2 Encode a true order explicitly](02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly)**
>
> [← Previous · 8.1 Turn category names into model inputs](README.md#turn-category-names-into-model-inputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-1-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-1.png)

<!-- learning-navigation: end 8.1.1 bottom -->
