<!-- node-id: 8.1; role: topic -->
# Turn category names into model inputs
<!-- learning-navigation: start 8.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 2 of 31 in this chapter**
> 📍 Course step 137 of 579 · Current lesson 8.1
>
> **[Next → 8.1.1 Give an unordered category its own column](01-give-an-unordered-category-its-own-column.md#give-an-unordered-category-its-own-column)**
>
> [← Previous · 8 Feature engineering and feature selection](../README.md#feature-engineering-and-feature-selection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-1)

<!-- learning-navigation: end 8.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How should a model distinguish service names? A category is a named group. Red, Blue and Green have no inherent numerical order. If Red becomes zero and Green two, a distance-based model can treat Green as farther from Red than Blue is. That interpretation is an encoding assumption. One-hot coding instead gives each category its own indicator column. With order Red,Blue,Green, Red becomes [1,0,0]. A tree implementation with native categorical handling can use another contract.

Fit the vocabulary using only permitted training records and retain column names/order for inference. Unknown, missing and rare values need explicit policies. Encodings that depend on the target additionally require leakage-safe training representations. The sections below distinguish nominal, ordinal, target-based and compact encodings. Choose based on the input meaning and validated model behavior.

![Input query → "Blue". Fitting and representation → Turn category names into model inputs. Checked result → [[0, 1, 0]].](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-1.py) contains

```python
from sklearn.preprocessing import OneHotEncoder
query = "Blue"
encoder = OneHotEncoder(categories=[["Red","Blue","Green"]],handle_unknown="ignore",sparse_output=False)
encoder.fit([["Red"],["Blue"],["Green"]])
result=encoder.transform([[query]])
assert result.shape==(1,3)
print(encoder.get_feature_names_out(["color"]).tolist())
print(result.astype(int).tolist())
```

Run

```text
python 08-feature-engineering-and-feature-selection/01-categorical-encoding/examples/8-1.py
```

Expected output

```text
['color_Red', 'color_Blue', 'color_Green']
[[0, 1, 0]]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

One-hot columns express membership. An all-zero unknown vector needs monitoring and can resemble a dropped reference category. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "Green"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-1.md) · [Fresh retry](practice/8-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [8.1.1 — Give an unordered category its own column](01-give-an-unordered-category-its-own-column.md)
- [8.1.2 — Encode a true order explicitly](02-encode-a-true-order-explicitly.md)
- [8.1.3 — Keep target information out of a row’s encoding](03-keep-target-information-out-of-a-row-s-encoding.md)
- [8.1.4 — Control a growing category vocabulary](04-control-a-growing-category-vocabulary.md)
<!-- learning-navigation: start 8.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 2 of 31 in this chapter**
> 📍 Course step 137 of 579 · Current lesson 8.1
>
> **[Next → 8.1.1 Give an unordered category its own column](01-give-an-unordered-category-its-own-column.md#give-an-unordered-category-its-own-column)**
>
> [← Previous · 8 Feature engineering and feature selection](../README.md#feature-engineering-and-feature-selection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1.png)

<!-- learning-navigation: end 8.1 bottom -->
