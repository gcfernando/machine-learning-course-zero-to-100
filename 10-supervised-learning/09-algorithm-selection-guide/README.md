<!-- node-id: 10.9; role: topic -->
# Choose from evidence and constraints
<!-- learning-navigation: start 10.9 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 23 of 23 in this chapter**
> 📍 Course step 206 of 579 · Current lesson 10.9
>
> **[Next → 11 Ensemble Learning](../../11-ensemble-learning/README.md#ensemble-learning)**
>
> [← Previous · 10.8.1 Declare the shape and cost of structured answers](../08-multi-class-and-multi-label-strategies/01-declare-the-shape-and-cost-of-structured-answers.md#declare-the-shape-and-cost-of-structured-answers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-9)

<!-- learning-navigation: end 10.9 top -->

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

Choose candidates from the objective, sample size, features, missingness, latency and interpretability requirements. A baseline can be retained when a complex model adds no development benefit. Linear models provide simple conditional effects, neighbors rely on distance, Naive Bayes relies on a likelihood factorization, kernels add flexible margins and trees represent threshold partitions. Forests and boosting combine trees and can improve tabular predictions, but their advantage depends on the task and tuning. K-means is a clustering method. Nearest-centroid classification is a separate supervised method.

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.9.](../../assets/figures/10-supervised-learning/09-algorithm-selection-guide/figures/10.9.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

## Run and inspect

The eight training rows and four development inputs are fixed before fitting. Every scaler or polynomial expansion belongs inside its Pipeline. The estimator and its parameters are declared before reading development errors. This exercise uses development rows for comparison and leaves the final test outside the script.

From the course folder run `python 10-supervised-learning/09-algorithm-selection-guide/examples/10.9.py`. The [complete file](examples/10.9.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error
x = np.arange(8, dtype=float).reshape(-1, 1)
y = 2 * x[:, 0] + 3
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = 2 * x_development[:, 0] + 3
model = DecisionTreeRegressor(max_depth=2, random_state=7)
model.fit(x, y)
prediction = model.predict(x_development)
print('development predictions', np.round(prediction, 4).tolist())
print('mean_absolute_error', round(mean_absolute_error(y_development, prediction), 4))
query = np.array([[3.5]])
print(f'fresh input {query[0, 0]:g}',  np.round(model.predict(query), 4).tolist())
```

Expected output

```text
development predictions [4.0, 8.0, 12.0, 16.0]
mean_absolute_error 0.0
fresh input 3.5 [8.0]
```

`fit` chooses values from training x and y. `predict` applies that saved choice. Square brackets select feature rows, `[:,0]` selects the first feature column, and `reshape(-1,1)` makes one feature per row. A development score summarizes the declared four rows and uses the named units. Four synthetic checks do not establish population accuracy. A missing import is resolved by installing [the chapter requirements](../requirements.txt) into the same interpreter.

<a id="quiz-10-9"></a>

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain which units the prediction uses and which rows selected its coefficients. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.9.md) · [Fresh retry](practice/10.9.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)
<!-- learning-navigation: start 10.9 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 23 of 23 in this chapter**
> 📍 Course step 206 of 579 · Current lesson 10.9
>
> **[Next → 11 Ensemble Learning](../../11-ensemble-learning/README.md#ensemble-learning)**
>
> [← Previous · 10.8.1 Declare the shape and cost of structured answers](../08-multi-class-and-multi-label-strategies/01-declare-the-shape-and-cost-of-structured-answers.md#declare-the-shape-and-cost-of-structured-answers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-9)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/09-algorithm-selection-guide/figures/10.9.png)

<!-- learning-navigation: end 10.9 bottom -->
