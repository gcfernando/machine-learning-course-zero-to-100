<!-- node-id: 9.3.3; role: section -->
# Keep candidate selection inside nested validation
<!-- learning-navigation: start 9.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 9 of 17 in this chapter**
> 📍 Course step 175 of 579 · Current lesson 9.3.3
>
> **[Next → 9.3.4 Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim)**
>
> [← Previous · 9.3.2 Respect group and time structure](02-respect-group-and-time-structure.md#respect-group-and-time-structure)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3-3)

<!-- learning-navigation: end 9.3.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can you use the same validation score to pick and judge a setting? Trying many candidates and reporting the best score favors lucky candidates. In nested cross-validation each outer training set runs its own inner search. The chosen candidate is then evaluated on the outer validation set that the inner loop never saw.

The outer scores estimate the whole selection procedure at that training size, not one globally fixed set of parameters. A final model can be refit on all permitted development data using a declared selection and calibration recipe. Keep any final holdout outside both loops. The tiny index example makes the isolation visible before using a larger learner.

![Outer holdout untouched. Inner train/validation search. Choose candidate in inner loop. Judge on outer holdout.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.3.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.3.py`.

```python
from sklearn.model_selection import KFold
ids = list(range(8))
for outer_train, outer_valid in KFold(n_splits=2).split(ids):
    print("outer", outer_valid.tolist())
    for inner_train, inner_valid in KFold(n_splits=2).split(outer_train):
        actual_train = outer_train[inner_train]
        actual_valid = outer_train[inner_valid]
        assert set(actual_train).isdisjoint(outer_valid)
        assert set(actual_valid).isdisjoint(outer_valid)
        print("inner", actual_train.tolist(), actual_valid.tolist())
```

Expected output

```text
outer [0, 1, 2, 3]
inner [6, 7] [4, 5]
inner [4, 5] [6, 7]
outer [4, 5, 6, 7]
inner [2, 3] [0, 1]
inner [0, 1] [2, 3]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-3-3"></a>

## Practical quiz

> [!TIP]
> With three candidate settings, two inner folds and two outer folds, count inner fits. Explain which result chooses a candidate. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.3.md) · [Fresh retry](practice/9.3.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 9 of 17 in this chapter**
> 📍 Course step 175 of 579 · Current lesson 9.3.3
>
> **[Next → 9.3.4 Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim)**
>
> [← Previous · 9.3.2 Respect group and time structure](02-respect-group-and-time-structure.md#respect-group-and-time-structure)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3-3)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.3.png)

<!-- learning-navigation: end 9.3.3 bottom -->
