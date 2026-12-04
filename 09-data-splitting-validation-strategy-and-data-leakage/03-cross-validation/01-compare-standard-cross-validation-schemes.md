<!-- node-id: 9.3.1; role: section -->
# Compare standard cross-validation schemes
<!-- learning-navigation: start 9.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 7 of 17 in this chapter**
> 📍 Course step 173 of 579 · Current lesson 9.3.1
>
> **[Next → 9.3.2 Respect group and time structure](02-respect-group-and-time-structure.md#respect-group-and-time-structure)**
>
> [← Previous · 9.3 Rotate development folds while preserving the contract](README.md#rotate-development-folds-while-preserving-the-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3-1)

<!-- learning-navigation: end 9.3.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which rotations fit your record structure? K-fold holds each group of rows out once. Stratified K-fold also balances labels. Leave-one-out fits nearly all rows each time but requires one fit per row and can have unstable performance estimates. Repeated K-fold changes partitions across recorded seeds; repetitions reduce dependence on a particular partition but reuse the same observations.

Count model fits before launching a search. Five folds and ten candidates require fifty inner fits before any refit. Keep the final test outside these loops. The example uses stratified folds on twelve independent labels and prints held-out class counts.

![12 balanced labels. 3 stratified folds. 8 fit;4 validate. Each validation:2 no,2 yes.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.1.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.1.py`.

```python
from sklearn.model_selection import StratifiedKFold
from collections import Counter
y = [0]*6 + [1]*6
for train, valid in StratifiedKFold(n_splits=3, shuffle=True, random_state=7).split([[i] for i in range(12)],y):
    print(len(train), Counter(y[i] for i in valid))
```

Expected output

```text
8 Counter({0: 2, 1: 2})
8 Counter({0: 2, 1: 2})
8 Counter({0: 2, 1: 2})
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-3-1"></a>

## Practical quiz

> [!TIP]
> Use two folds. Report each fitting size and validation class counts. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.1.md) · [Fresh retry](practice/9.3.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 7 of 17 in this chapter**
> 📍 Course step 173 of 579 · Current lesson 9.3.1
>
> **[Next → 9.3.2 Respect group and time structure](02-respect-group-and-time-structure.md#respect-group-and-time-structure)**
>
> [← Previous · 9.3 Rotate development folds while preserving the contract](README.md#rotate-development-folds-while-preserving-the-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3-1)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.1.png)

<!-- learning-navigation: end 9.3.1 bottom -->
