<!-- node-id: 8.5.2; role: section -->
# Compare feature subsets within development
<!-- learning-navigation: start 8.5.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 24 of 31 in this chapter**
> 📍 Course step 159 of 579 · Current lesson 8.5.2
>
> **[Next → 8.5.3 Inspect selection inside model fitting](03-inspect-selection-inside-model-fitting.md#inspect-selection-inside-model-fitting)**
>
> [← Previous · 8.5.1 Match a filter statistic to its inputs](01-match-a-filter-statistic-to-its-inputs.md#match-a-filter-statistic-to-its-inputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-5-2)

<!-- learning-navigation: end 8.5.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What does a wrapper optimize? Forward selection begins with a small subset and adds the feature giving the best declared validation score. Backward elimination removes features. Recursive Feature Elimination uses fitted weights or importance repeatedly; RFECV adds cross-validation. Exhaustive search grows rapidly with feature count and genetic search uses a heuristic. Each additional comparison can overfit development decisions if validation is repeatedly reused.

This wrapper selects one of two features using three development folds and a linear regression model. The first feature is x and the second alternates zero/one. The target is twice x. The candidate family and score are fixed before selection. There are no final-test outcomes in this demonstration. A future query uses the selected mask and a refitted development model. Real grouped/time-dependent data require corresponding fold generators.

![Input query → [10,0]. Fitting and representation → Compare feature subsets within development. Checked result → [True, False].](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-5-2.py) contains

```python
import numpy as np
from sklearn.feature_selection import SequentialFeatureSelector
from sklearn.linear_model import LinearRegression
query = [10,0]
training=np.array([[i,i%2] for i in range(9)])
target=2*training[:,0]
selector=SequentialFeatureSelector(LinearRegression(),n_features_to_select=1,cv=3,scoring="neg_mean_absolute_error").fit(training,target)
model=LinearRegression().fit(selector.transform(training),target)
print(selector.get_support().tolist())
print(round(float(model.predict(selector.transform([query]))[0]),4))
assert selector.get_support().tolist()==[True,False]
```

Run

```text
python 08-feature-engineering-and-feature-selection/05-feature-selection/examples/8-5-2.py
```

Expected output

```text
[True, False]
20.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Validation scores choose the mask using development data. The frozen representation is reused for each query. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-5-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [11,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-5-2.md) · [Fresh retry](practice/8-5-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.5.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 24 of 31 in this chapter**
> 📍 Course step 159 of 579 · Current lesson 8.5.2
>
> **[Next → 8.5.3 Inspect selection inside model fitting](03-inspect-selection-inside-model-fitting.md#inspect-selection-inside-model-fitting)**
>
> [← Previous · 8.5.1 Match a filter statistic to its inputs](01-match-a-filter-statistic-to-its-inputs.md#match-a-filter-statistic-to-its-inputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-5-2)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-2.png)

<!-- learning-navigation: end 8.5.2 bottom -->
