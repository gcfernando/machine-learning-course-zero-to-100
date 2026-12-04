<!-- node-id: 1.2.4; role: section -->
# Choose a library around a checked interface
<!-- learning-navigation: start 1.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 10 of 17 in this chapter**
> 📍 Course step 18 of 579 · Current lesson 1.2.4
>
> **[Next → 1.2.5 Trace shape, ownership and memory](05-array-and-table-operations.md#trace-shape-ownership-and-memory)**
>
> [← Previous · 1.2.3 Create axes with correct units and input values](03-visualization-libraries.md#save-a-labeled-parcel-plot)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-2-4)

<!-- learning-navigation: end 1.2.4 top -->

Which part of an analysis prepares inputs, and which part learns a prediction rule? Complete arrays and tables first. Fitting chooses values from training examples. Predicting applies the saved choice to new inputs.

Training pairs (1,3), (2,5), (3,7) follow the rule two times input plus one. For a new input four, the prediction is nine. A baseline can instead always return the mean training answer five. Two held-out examples are a demonstration check, so do not select a new candidate after reading their answers.

![Training x      1   2   3. Training y      3   5   7. Frozen rule     y = 2*x + 1. New x = 4       prediction 9](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1.2.4.png)

Read the rows from top to bottom. The printed values are the text equivalent of the diagram. You can compare them with the output below.

## Run the calculation

Use the course folder as your working directory. Install the packages from [the chapter requirements](../requirements.txt) with `python -m pip install -r 01-prerequisites-programming-and-tooling/requirements.txt`. Save or open [the example](examples/1.2.4.py), then run

```powershell
python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/1.2.4.py
```

```python
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_score
from scipy import stats

x = np.array([[1.0], [2.0], [3.0]])
y = np.array([3.0, 5.0, 7.0])
prepare = ColumnTransformer([("number", StandardScaler(), [0])])
model = make_pipeline(prepare, LinearRegression())
model.fit(x, y)
print(model.predict([[4.0]]).round(6).tolist())
print(prepare.transform(x).shape)
cv = KFold(n_splits=3)
scores = cross_val_score(model, x, y, cv=cv, scoring="neg_mean_absolute_error")
print(np.abs(scores).round(6).tolist())
print("baseline", float(y.mean()))
print("training mean", float(stats.describe(y).mean))
```

Expected output

```text
[9.0]
(3, 1)
[0.0, 0.0, 0.0]
baseline 5.0
training mean 5.0
```

`fit` learns the scaler and regression from the three training rows. `transform` applies the stored preparation. `predict` returns the response. ColumnTransformer selects columns for different transformations. Pipeline keeps that preparation inside each cross-validation fitting fold. The reported cross-validation score is negative absolute error because this interface treats larger scores as better. These perfectly generated rows say little about future noisy data. The [library families guide](library-families.md) places boosting, neural, statistical and text libraries beside this interface.

<a id="quiz-1-2-4"></a>

## Practical quiz

> [!TIP]
> Using training inputs [1,2,3] and answers [4,7,10], predict input four before running. Report the constant baseline too. Attempt this before opening the worked answer.

<details><summary><strong>Optional hint</strong></summary>

Change the input data first. Trace the expression one step at a time, then compare your prediction with the program.
</details>

[Worked answer](solutions/1.2.4.md) · [Fresh retry](practice/1.2.4.md)

You are ready when your changed program runs and you can explain its result. If it differs, revisit the hand calculation, fix one cause and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md)

[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 10 of 17 in this chapter**
> 📍 Course step 18 of 579 · Current lesson 1.2.4
>
> **[Next → 1.2.5 Trace shape, ownership and memory](05-array-and-table-operations.md#trace-shape-ownership-and-memory)**
>
> [← Previous · 1.2.3 Create axes with correct units and input values](03-visualization-libraries.md#save-a-labeled-parcel-plot)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-2-4)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1.2.4.png)

<!-- learning-navigation: end 1.2.4 bottom -->
