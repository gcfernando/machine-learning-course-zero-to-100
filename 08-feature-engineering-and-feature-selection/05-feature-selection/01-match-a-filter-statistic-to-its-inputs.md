<!-- node-id: 8.5.1; role: section -->
# Match a filter statistic to its inputs
<!-- learning-navigation: start 8.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 23 of 31 in this chapter**
> 📍 Course step 158 of 579 · Current lesson 8.5.1
>
> **[Next → 8.5.2 Compare feature subsets within development](02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development)**
>
> [← Previous · 8.5 Keep a feature only for a stated reason](README.md#keep-a-feature-only-for-a-stated-reason)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-5-1)

<!-- learning-navigation: end 8.5.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which association statistic matches the target and feature domain? Variance filtering detects nearly constant columns without using targets. Correlation filtering can remove redundant numerical columns, although nonlinear dependence can be missed. ANOVA F-tests compare a numerical feature across categorical-target groups. F-regression or Pearson correlation assess linear association with numerical targets. Chi-square feature scores need nonnegative input, such as counts. Mutual information can detect broader dependence but its estimates depend on sample size and estimator settings.

The fixture gives count [1,2,3,4,5,6], a constant feature and target [2,4,6,8,10,12]. Keep the varying feature before applying a target-aware statistic. This code focuses on the nonnegative-domain contract for chi-square. Its score does not prove a causal relationship or a useful decision rule. Fit selection in the training fold and compare task performance on development validation data.

![Input query → [3,0]. Fitting and representation → Match a filter statistic to its inputs. Checked result → [2.6667, 0.0] 0.](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-5-1.py) contains

```python
import numpy as np
from sklearn.feature_selection import chi2
query = [3,0]
training=np.array([[0,1],[1,1],[2,1],[3,1]])
labels=[0,0,1,1]
scores,_=chi2(training,labels)
selected=int(np.argmax(scores))
print(np.round(scores,4).tolist(),selected)
print(query[selected])
assert np.all(training>=0) and selected==0
```

Run

```text
python 08-feature-engineering-and-feature-selection/05-feature-selection/examples/8-5-1.py
```

Expected output

```text
[2.6667, 0.0] 0
3
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The first count feature has the larger chi-square score. Negative transformed counts would violate this statistic’s input contract. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-5-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [5,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-5-1.md) · [Fresh retry](practice/8-5-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 23 of 31 in this chapter**
> 📍 Course step 158 of 579 · Current lesson 8.5.1
>
> **[Next → 8.5.2 Compare feature subsets within development](02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development)**
>
> [← Previous · 8.5 Keep a feature only for a stated reason](README.md#keep-a-feature-only-for-a-stated-reason)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-5-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-1.png)

<!-- learning-navigation: end 8.5.1 bottom -->
