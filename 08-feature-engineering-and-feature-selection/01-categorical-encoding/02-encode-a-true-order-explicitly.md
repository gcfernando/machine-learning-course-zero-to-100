<!-- node-id: 8.1.2; role: section -->
# Encode a true order explicitly
<!-- learning-navigation: start 8.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 4 of 31 in this chapter**
> 📍 Course step 139 of 579 · Current lesson 8.1.2
>
> **[Next → 8.1.3 Keep target information out of a row’s encoding](03-keep-target-information-out-of-a-row-s-encoding.md#keep-target-information-out-of-a-rows-encoding)**
>
> [← Previous · 8.1.1 Give an unordered category its own column](01-give-an-unordered-category-its-own-column.md#give-an-unordered-category-its-own-column)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-1-2)

<!-- learning-navigation: end 8.1.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What order do Low,Medium,High represent? Set the category order in the feature contract. Low maps to zero, Medium to one and High to two. The ordering is meaningful, while equal spacing between levels is an additional model assumption. A linear model treats a one-step change consistently unless further features change its form.

OrdinalEncoder with explicit categories encodes input features. LabelEncoder is intended for target labels and its sorting can violate feature order. Use a reserved code for unfamiliar values and decide how a downstream model interprets it. Encoding a nominal category with integers can impose a false distance or order even for some tree splits.

![Input query → "Medium". Fitting and representation → Encode a true order explicitly. Checked result → 1.](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-1-2.py) contains

```python
from sklearn.preprocessing import OrdinalEncoder
query = "Medium"
encoder=OrdinalEncoder(categories=[["Low","Medium","High"]],handle_unknown="use_encoded_value",unknown_value=-1)
encoder.fit([["Low"],["High"]])
print(int(encoder.transform([[query]])[0,0]))
```

Run

```text
python 08-feature-engineering-and-feature-selection/01-categorical-encoding/examples/8-1-2.py
```

Expected output

```text
1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The declared order gives 0,1,2. Unknown -1 is a contract code, not evidence that the category is below Low. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-1-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "High"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-1-2.md) · [Fresh retry](practice/8-1-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 4 of 31 in this chapter**
> 📍 Course step 139 of 579 · Current lesson 8.1.2
>
> **[Next → 8.1.3 Keep target information out of a row’s encoding](03-keep-target-information-out-of-a-row-s-encoding.md#keep-target-information-out-of-a-rows-encoding)**
>
> [← Previous · 8.1.1 Give an unordered category its own column](01-give-an-unordered-category-its-own-column.md#give-an-unordered-category-its-own-column)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-1-2)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-2.png)

<!-- learning-navigation: end 8.1.2 bottom -->
