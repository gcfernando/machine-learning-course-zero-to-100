<!-- node-id: 10.1; role: topic -->
# Regression baseline
<!-- learning-navigation: start 10.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 2 of 23 in this chapter**
> 📍 Course step 185 of 579 · Current lesson 10.1
>
> **[Next → 10.2 A fitted line on measured inputs](../02-linear-models-for-regression/README.md#a-fitted-line-on-measured-inputs)**
>
> [← Previous · 10 Supervised learning](../README.md#supervised-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-1)

<!-- learning-navigation: end 10.1 top -->

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

Training responses are 3, 5, 7, 9, 11, 13, 15 and 17. Their sum is 80. Divide by eight to get the constant baseline ten. A median baseline minimizes absolute training error. A majority-class baseline returns the training majority for classification. Forecasting needs a temporal baseline such as the most recent value or a declared seasonal lag.

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.1.](../../assets/figures/10-supervised-learning/01-baselines/figures/10.1.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

## Run and inspect

The eight training rows and four development inputs are fixed before fitting. Every scaler or polynomial expansion belongs inside its Pipeline. The estimator and its parameters are declared before reading development errors. This exercise uses development rows for comparison and leaves the final test outside the script.

From the course folder run `python 10-supervised-learning/01-baselines/examples/10.1.py`. The [complete file](examples/10.1.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error
x = np.arange(8, dtype=float).reshape(-1, 1)
y = 2 * x[:, 0] + 3
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = 2 * x_development[:, 0] + 3
model = DummyRegressor(strategy='mean')
model.fit(x, y)
prediction = model.predict(x_development)
print('development predictions', np.round(prediction, 4).tolist())
print('mean_absolute_error', round(mean_absolute_error(y_development, prediction), 4))
query = np.array([[3.5]])
print(f'fresh input {query[0, 0]:g}',  np.round(model.predict(query), 4).tolist())
```

Expected output

```text
development predictions [10.0, 10.0, 10.0, 10.0]
mean_absolute_error 4.0
fresh input 3.5 [10.0]
```

`fit` chooses values from training x and y. `predict` applies that saved choice. Square brackets select feature rows, `[:,0]` selects the first feature column, and `reshape(-1,1)` makes one feature per row. A development score summarizes the declared four rows and uses the named units. Four synthetic checks do not establish population accuracy. A missing import is resolved by installing [the chapter requirements](../requirements.txt) into the same interpreter.

<a id="quiz-10-1"></a>

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain which units the prediction uses and which rows selected its coefficients. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.1.md) · [Fresh retry](practice/10.1.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 10.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 2 of 23 in this chapter**
> 📍 Course step 185 of 579 · Current lesson 10.1
>
> **[Next → 10.2 A fitted line on measured inputs](../02-linear-models-for-regression/README.md#a-fitted-line-on-measured-inputs)**
>
> [← Previous · 10 Supervised learning](../README.md#supervised-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-1)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/01-baselines/figures/10.1.png)

<!-- learning-navigation: end 10.1 bottom -->
