<!-- node-id: 10.7; role: topic -->
# Read a root split and its leaves
<!-- learning-navigation: start 10.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 20 of 23 in this chapter**
> 📍 Course step 203 of 579 · Current lesson 10.7
>
> **[Next → 10.8 Choose whether labels can occur together](../08-multi-class-and-multi-label-strategies/README.md#choose-whether-labels-can-occur-together)**
>
> [← Previous · 10.6 Fit a margin on a scaled feature](../06-support-vector-machines-svm/README.md#fit-a-margin-on-a-scaled-feature)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-7)

<!-- learning-navigation: end 10.7 top -->

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

A tree asks a feature question at its root, follows branches and returns a leaf prediction. A threshold halfway between three and four separates these training labels. Gini and entropy measure class mixing, and regression trees reduce squared or absolute response error. CART builds binary trees; ID3 and C4.5 are related historical decision-tree approaches with different criteria and handling. Depth, minimum leaf size and cost-complexity pruning constrain fitting. Trees need no scale normalization for their numerical comparisons, but categorical encoding and input contracts still matter. A small input change can alter the chosen tree.

![Hollow circles show eight training observations. Crosses show the four frozen development predictions for 10.7.](../../assets/figures/10-supervised-learning/07-decision-trees/figures/10.7.png)

Look first at the hollow circles, then compare the four crosses. The horizontal axis carries the same known input at training and prediction. The vertical units name the output being assessed. Differences between a circle and a nearby cross are meaningful only after accounting for their different input locations.

## Run and inspect

The eight training rows and four development inputs are fixed before fitting. Every scaler or polynomial expansion belongs inside its Pipeline. The estimator and its parameters are declared before reading development errors. This exercise uses development rows for comparison and leaves the final test outside the script.

From the course folder run `python 10-supervised-learning/07-decision-trees/examples/10.7.py`. The [complete file](examples/10.7.py) also draws the local figure. Its numerical calculation is

```python
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
x = np.arange(8, dtype=float).reshape(-1, 1)
y = (x[:, 0] >= 4).astype(int)
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = (x_development[:, 0] >= 4).astype(int)
model = DecisionTreeClassifier(max_depth=2, min_samples_leaf=2, random_state=7)
model.fit(x, y)
prediction = model.predict(x_development)
print('development predictions', np.round(prediction, 4).tolist())
print('accuracy_score', round(accuracy_score(y_development, prediction), 4))
query = np.array([[3.5]])
print(f'fresh input {query[0, 0]:g}',  np.round(model.predict(query), 4).tolist())
```

Expected output

```text
development predictions [0, 0, 1, 1]
accuracy_score 1.0
fresh input 3.5 [0]
```

`fit` chooses values from training x and y. `predict` applies that saved choice. Square brackets select feature rows, `[:,0]` selects the first feature column, and `reshape(-1,1)` makes one feature per row. A development score summarizes the declared four rows and uses the named units. Four synthetic checks do not establish population accuracy. A missing import is resolved by installing [the chapter requirements](../requirements.txt) into the same interpreter.

<a id="quiz-10-7"></a>

## Practical quiz

> [!TIP]
> Keep the fitted estimator and training inputs fixed. Replace only the fresh query 3.5 by 2.25 and predict its output before running. Report the resulting response and explain why a class label differs from a calibrated probability. Do not use that answer to refit a new candidate on development outcomes.

<details><summary><strong>Optional hint</strong></summary>

Locate the query among the training inputs, inspect the fitted rule, then compare your prediction with its output.
</details>

[Worked answer](solutions/10.7.md) · [Fresh retry](practice/10.7.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)
<!-- learning-navigation: start 10.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 20 of 23 in this chapter**
> 📍 Course step 203 of 579 · Current lesson 10.7
>
> **[Next → 10.8 Choose whether labels can occur together](../08-multi-class-and-multi-label-strategies/README.md#choose-whether-labels-can-occur-together)**
>
> [← Previous · 10.6 Fit a margin on a scaled feature](../06-support-vector-machines-svm/README.md#fit-a-margin-on-a-scaled-feature)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-7)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/07-decision-trees/figures/10.7.png)

<!-- learning-navigation: end 10.7 bottom -->
