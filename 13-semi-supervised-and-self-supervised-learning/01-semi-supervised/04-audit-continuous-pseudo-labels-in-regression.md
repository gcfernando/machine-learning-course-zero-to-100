<!-- node-id: 13.1.4; role: section -->
# Audit continuous pseudo-labels in regression
<!-- learning-navigation: start 13.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 6 of 14 in this chapter**
> 📍 Course step 247 of 579 · Current lesson 13.1.4
>
> **[Next → 13.2 Create supervision from the input itself](../02-self-supervised/README.md#create-supervision-from-the-input-itself)**
>
> [← Previous · 13.1.3 Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-1-4)

<!-- learning-navigation: end 13.1.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can a generated number harm an extrapolation? Two human labels follow y=x at x=0 and1. A linear labeled-only regressor predicts four at x=4. A one-neighbor teacher labels unseen x=2 and3 as one because the nearest labeled point is x=1. Fitting a linear model to those pseudo-labels flattens the slope. The final row remains untouched until both procedures are declared.

Regression pseudo-labels are continuous and can propagate uncertainty rather than class confidence. Co-training regressors use different views; COREG is a regression-specific co-training method. Separate a method illustration from reproducing that algorithm. Our bounded fixture shows mismatch damage and preserves one labeled-only comparison. Evaluate uncertainty, acquisition and target coverage before adding pseudo-labels.

![Human labels(0,0),(1,1). Teacher pseudo(2,1),(3,1). Baseline at4 ->4. Augmented at4 ->1.5.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.1.4.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/01-semi-supervised/examples/13.1.4.py`.

```python
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
import numpy as np
X = np.array([[0.],[1.]])
y = np.array([0.,1.])
baseline = LinearRegression().fit(X,y)
teacher = KNeighborsRegressor(n_neighbors=1).fit(X,y)
unlabeled = np.array([[2.],[3.]])
pseudo = teacher.predict(unlabeled)
augmented = LinearRegression().fit(np.vstack([X,unlabeled]),np.r_[y,pseudo])
print(pseudo.tolist())
for model in [baseline,augmented]:
    p = float(model.predict([[4.]])[0])
    print(round(p,6), round(abs(4-p),6))
```

Expected output

```text
[1.0, 1.0]
4.0 0.0
1.5 2.5
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-1-4"></a>

## Practical quiz

> [!TIP]
> Evaluate the frozen two models at x=5 with true y=5. Compare absolute errors and explain the source of the degradation. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.1.4.md) · [Fresh retry](practice/13.1.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 13.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 6 of 14 in this chapter**
> 📍 Course step 247 of 579 · Current lesson 13.1.4
>
> **[Next → 13.2 Create supervision from the input itself](../02-self-supervised/README.md#create-supervision-from-the-input-itself)**
>
> [← Previous · 13.1.3 Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-1-4)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.4.png)

<!-- learning-navigation: end 13.1.4 bottom -->
