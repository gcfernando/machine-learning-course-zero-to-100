<!-- node-id: 8.5.6; role: section -->
# Measure how a selected feature changes across folds
<!-- learning-navigation: start 8.5.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 28 of 31 in this chapter**
> 📍 Course step 163 of 579 · Current lesson 8.5.6
>
> **[Next → 8.6 Reduce dimensions without using future outcomes](../06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes)**
>
> [← Previous · 8.5.5 Read a feature comparison with its units](05-read-a-feature-comparison-with-its-units.md#read-a-feature-comparison-with-its-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-5-6)

<!-- learning-navigation: end 8.5.6 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Would a slightly different development sample select the same column? Stability is a property of the selection procedure and data, not just one final mask. In each valid development fold, fit preprocessing and feature selection on its fitting rows, fit the model there, then compute permutation importance on that fold’s held-out rows. Count how often each feature is selected and inspect coefficient variation in the same representation.

This artificial table has independent row units, one linear signal and an alternating nuisance feature. Three deterministic shuffled folds are appropriate for the declared i.i.d. exercise, while temporal or repeated-entity data need a different splitter. The example records the mask frequency and validation error per fold. Correlated substitutes could split credit and lower apparent single-column stability even when predictive performance is stable. Keep final-test outcomes outside this comparison.

![Input query → [20,0]. Fitting and representation → Measure how a selected feature changes across folds. Checked result → [3, 0].](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-5-6.py) contains

```python
import numpy as np
from sklearn.model_selection import KFold
from sklearn.feature_selection import SelectKBest,f_regression
from sklearn.linear_model import LinearRegression
from sklearn.inspection import permutation_importance
query = [20,0]
X=np.array([[i,i%2] for i in range(15)],dtype=float)
y=2*X[:,0]+np.array([.1,-.1,0]*5)
selected=np.zeros(2,dtype=int)
for fit_ids,valid_ids in KFold(3,shuffle=True,random_state=7).split(X):
    selector=SelectKBest(f_regression,k=1).fit(X[fit_ids],y[fit_ids])
    selected+=selector.get_support()
    model=LinearRegression().fit(selector.transform(X[fit_ids]),y[fit_ids])
    held=selector.transform(X[valid_ids])
    imp=permutation_importance(model,held,y[valid_ids],n_repeats=3,random_state=0,scoring="neg_mean_absolute_error")
    assert imp.importances_mean[0]>0
    prediction=model.predict(held)
    validation_mae=float(np.mean(np.abs(y[valid_ids]-prediction)))
    print(selector.get_support().tolist(),np.round(model.coef_,4).tolist(),round(validation_mae,4),np.round(imp.importances_mean,4).tolist())
print(selected.tolist())
final_selector=SelectKBest(f_regression,k=1).fit(X,y)
final_model=LinearRegression().fit(final_selector.transform(X),y)
print(round(float(final_model.predict(final_selector.transform([query]))[0]),4))
```

Run

```text
python 08-feature-engineering-and-feature-selection/05-feature-selection/examples/8-5-6.py
```

Expected output

```text
[True, False] [1.9968] 0.0464 [5.8314]
[True, False] [2.0018] 0.0971 [8.992]
[True, False] [1.998] 0.0933 [4.989]
[3, 0]
39.9768
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A selection count of three means the same feature was retained in all three development folds. It does not prove universal stability. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-5-6"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [21,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-5-6.md) · [Fresh retry](practice/8-5-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.5.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 28 of 31 in this chapter**
> 📍 Course step 163 of 579 · Current lesson 8.5.6
>
> **[Next → 8.6 Reduce dimensions without using future outcomes](../06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes)**
>
> [← Previous · 8.5.5 Read a feature comparison with its units](05-read-a-feature-comparison-with-its-units.md#read-a-feature-comparison-with-its-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-5-6)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-6.png)

<!-- learning-navigation: end 8.5.6 bottom -->
