<!-- node-id: 10.8.1; role: section -->
# Declare the shape and cost of structured answers
<!-- learning-navigation: start 10.8.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 22 of 23 in this chapter**
> 📍 Course step 205 of 579 · Current lesson 10.8.1
>
> **[Next → 10.9 Choose from evidence and constraints](../09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints)**
>
> [← Previous · 10.8 Choose whether labels can occur together](README.md#choose-whether-labels-can-occur-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-8-1)

<!-- learning-navigation: end 10.8.1 top -->

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

An ordinal rating orders classes but does not automatically make adjacent steps equally costly. A hierarchy puts labels under parents and can grade mistakes by their paths. A multi-label vector can contain several positive entries. A multi-output table can mix numerical targets, while a sequence predicts ordered positions. Multi-task learning shares parameters or representations across related tasks and is distinct from merely returning several columns. The structured-output activity below makes those shapes explicit.

![Predicting 4 instead of 5 is one ordered step away. Predicting 1 instead of 5 is four steps away.](../../assets/figures/10-supervised-learning/08-multi-class-and-multi-label-strategies/figures/10.8.1.png)

Read the vertical axis as ordered rating steps under an equal-step assumption. A project cost table can grade those errors differently.

## Run and inspect

This shape exercise uses declared true ratings and example output arrays. It performs no fitting. An ordinal distance requires a stated equal-step convention. Compare the output shape with the target contract before choosing a loss or evaluation metric.

From the course folder run `python 10-supervised-learning/08-multi-class-and-multi-label-strategies/examples/10.8.1.py`. The [complete file](examples/10.8.1.py) also draws the local figure. Its numerical calculation is

```python
import numpy as np
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

true_rating=np.array([5,5])
prediction=np.array([4,1])
distance=np.abs(true_rating-prediction)
multilabel=np.array([[1,0,1],[0,1,1]])
multioutput=np.array([[8.,18.],[10.,20.]])
sequence=np.array([[1,2,3]])
print("rating distances",distance.tolist())
print("multilabel shape",multilabel.shape)
print("multioutput shape",multioutput.shape)
print("sequence shape",sequence.shape)

```

Expected output

```text
rating distances [1, 4]
multilabel shape (2, 3)
multioutput shape (2, 2)
sequence shape (1, 3)
```

The subtraction forms rating errors, and np.abs reports their step distances. A 2 by 3 multi-label matrix means two examples and three binary labels per example. A 2 by 2 numerical target matrix has two numerical outputs per example. A sequence also needs its order and element meaning declared. Shape equality alone cannot establish compatible semantics.

<a id="quiz-10-8-1"></a>

## Practical quiz

> [!TIP]
> Two true ratings are both four. Predictions are three and one. Compute the ordered distances and the mean distance, then explain why a 2 by 3 multi-label output represents a different target contract.

<details><summary><strong>Optional hint</strong></summary>

Subtract predicted ratings from their true ratings and take absolute values. Then name what a row and a column mean.
</details>

[Worked answer](solutions/10.8.1.md) · [Fresh retry](practice/10.8.1.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)
<!-- learning-navigation: start 10.8.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 22 of 23 in this chapter**
> 📍 Course step 205 of 579 · Current lesson 10.8.1
>
> **[Next → 10.9 Choose from evidence and constraints](../09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints)**
>
> [← Previous · 10.8 Choose whether labels can occur together](README.md#choose-whether-labels-can-occur-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-8-1)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/08-multi-class-and-multi-label-strategies/figures/10.8.1.png)

<!-- learning-navigation: end 10.8.1 bottom -->
