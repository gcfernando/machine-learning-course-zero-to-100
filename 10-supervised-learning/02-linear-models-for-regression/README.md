<!-- node-id: 10.2; role: topic -->
# A fitted line on measured inputs
<!-- learning-navigation: start 10.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 3 of 23 in this chapter**
> 📍 Course step 186 of 579 · Current lesson 10.2
>
> **[Next → 10.2.1 Fit linear regression with a stable solver](01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)**
>
> [← Previous · 10.1 Regression baseline](../01-baselines/README.md#regression-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-2)

<!-- learning-navigation: end 10.2 top -->

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

The synthetic relation is y equals two times x plus three. For x=2 the observed value is seven. Increasing x by one increases the response by two. With multiple features, each coefficient describes a conditional change while holding the others fixed. Prediction and causal interpretation require different assumptions.

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.2.](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

## Run and inspect

The eight training rows and four development inputs are fixed before fitting. Every scaler or polynomial expansion belongs inside its Pipeline. The estimator and its parameters are declared before reading development errors. This exercise uses development rows for comparison and leaves the final test outside the script.

From the course folder run `python 10-supervised-learning/02-linear-models-for-regression/examples/10.2.py`. The [complete file](examples/10.2.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
x = np.arange(8, dtype=float).reshape(-1, 1)
y = 2 * x[:, 0] + 3
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = 2 * x_development[:, 0] + 3
model = LinearRegression()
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
fresh input 3.5 [10.0]
```

`fit` chooses values from training x and y. `predict` applies that saved choice. Square brackets select feature rows, `[:,0]` selects the first feature column, and `reshape(-1,1)` makes one feature per row. A development score summarizes the declared four rows and uses the named units. Four synthetic checks do not establish population accuracy. A missing import is resolved by installing [the chapter requirements](../requirements.txt) into the same interpreter.

<a id="quiz-10-2"></a>

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain which units the prediction uses and which rows selected its coefficients. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.2.md) · [Fresh retry](practice/10.2.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [10.2.1 Fit linear regression with a stable solver](01-fit-linear-regression-with-a-stable-solver.md)
- [10.2.2 Expand a polynomial feature inside the pipeline](02-expand-a-polynomial-feature-inside-the-pipeline.md)
- [10.2.3 Shrink a coefficient using training-fold evidence](03-shrink-a-coefficient-using-training-fold-evidence.md)
- [10.2.4 Reduce sensitivity to one large residual](04-reduce-sensitivity-to-one-large-residual.md)
- [10.2.5 Distinguish count responses from multiple outputs](05-distinguish-count-responses-from-multiple-outputs.md)
- [10.2.6 Return a transformed target to currency units](06-return-a-transformed-target-to-currency-units.md)
- [10.2.7 Combine occurrence and positive count size](07-combine-occurrence-and-positive-count-size.md)
<!-- learning-navigation: start 10.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 3 of 23 in this chapter**
> 📍 Course step 186 of 579 · Current lesson 10.2
>
> **[Next → 10.2.1 Fit linear regression with a stable solver](01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)**
>
> [← Previous · 10.1 Regression baseline](../01-baselines/README.md#regression-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-2)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.png)

<!-- learning-navigation: end 10.2 bottom -->
