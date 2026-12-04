<!-- node-id: 8.3.1; role: section -->
# Declare bin edges and boundary inclusion
<!-- learning-navigation: start 8.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 16 of 31 in this chapter**
> 📍 Course step 151 of 579 · Current lesson 8.3.1
>
> **[Next → 8.3.2 Inspect polynomial terms and interactions](02-inspect-polynomial-terms-and-interactions.md#inspect-polynomial-terms-and-interactions)**
>
> [← Previous · 8.3 Build a feature that exists at prediction time](README.md#build-a-feature-that-exists-at-prediction-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-3-1)

<!-- learning-navigation: end 8.3.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which bin contains age twelve? Domain-defined integer-age bins can use Child from zero through twelve, Teen thirteen through nineteen and Adult twenty through sixty. For nonnegative integer ages, left/right inclusion is unambiguous in those stated ranges. A continuous age needs exact interval endpoints instead of informal rounded labels.

Equal-width bins divide the numerical range. Equal-frequency bins use fitted quantiles. Domain bins use a declared contract, and model-based bins use fitted splits. Fitted edges need training-only estimation. Binning discards within-bin variation. A linear model may gain a threshold feature while a decision tree can already learn splits. Do not silently force values outside the domain into the nearest label.

![Input query → 12. Fitting and representation → Declare bin edges and boundary inclusion. Checked result → Child.](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-3-1.py) contains

```python
query = 12
if type(query) is not int or not 0<=query<=60:
    raise ValueError("age must be an integer from 0 to 60")
if query<=12:
    label="Child"
elif query<=19:
    label="Teen"
else:
    label="Adult"
print(label)
```

Run

```text
python 08-feature-engineering-and-feature-selection/03-feature-construction/examples/8-3-1.py
```

Expected output

```text
Child
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The boundary policy determines the output. Check twelve/thirteen and nineteen/twenty when changing bins. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-3-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 13`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-3-1.md) · [Fresh retry](practice/8-3-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 16 of 31 in this chapter**
> 📍 Course step 151 of 579 · Current lesson 8.3.1
>
> **[Next → 8.3.2 Inspect polynomial terms and interactions](02-inspect-polynomial-terms-and-interactions.md#inspect-polynomial-terms-and-interactions)**
>
> [← Previous · 8.3 Build a feature that exists at prediction time](README.md#build-a-feature-that-exists-at-prediction-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-3-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-1.png)

<!-- learning-navigation: end 8.3.1 bottom -->
