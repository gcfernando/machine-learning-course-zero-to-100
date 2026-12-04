<!-- node-id: 9.3; role: topic -->
# Rotate development folds while preserving the contract
<!-- learning-navigation: start 9.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 6 of 17 in this chapter**
> 📍 Course step 172 of 579 · Current lesson 9.3
>
> **[Next → 9.3.1 Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes)**
>
> [← Previous · 9.2.2 Stratify when class proportions matter](../02-hold-out/02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3)

<!-- learning-navigation: end 9.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

How can each development record be checked once? Divide six records into three folds of two. Train on four and predict the two held out; rotate until each record has one out-of-fold prediction. This tests a training procedure on less than the full dataset. Fit each preprocessing rule anew inside its fitting fold.

The same fold results can select a candidate, but then they provide optimistic evidence for that selected candidate's performance. Nested validation or a separate final set addresses that selection step. Store fold assignments and report per-fold denominators. Dependencies mean fold scores are not automatically independent samples for a simple confidence interval.

![6 development records. 3 held-out pairs. Each record predicted once. Fit transforms inside each fold.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.py`.

```python
from sklearn.model_selection import KFold
seen = []
for train, valid in KFold(n_splits=3).split(range(6)):
    print(train.tolist(), valid.tolist())
    assert set(train).isdisjoint(valid)
    seen.extend(valid.tolist())
assert sorted(seen) == list(range(6))
```

Expected output

```text
[2, 3, 4, 5] [0, 1]
[0, 1, 4, 5] [2, 3]
[0, 1, 2, 3] [4, 5]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-3"></a>

## Practical quiz

> [!TIP]
> Use n_splits=2. How many records fit and validate in each fold? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.md) · [Fresh retry](practice/9.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [9.3.1 Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md)
- [9.3.2 Respect group and time structure](02-respect-group-and-time-structure.md)
- [9.3.3 Keep candidate selection inside nested validation](03-keep-candidate-selection-inside-nested-validation.md)
- [9.3.4 Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md)
- [9.3.5 Distinguish future existing and new customers](05-distinguish-future-existing-and-new-customers.md)
- [9.3.6 Weight evaluation for the intended population](06-weight-evaluation-for-the-intended-population.md)
<!-- learning-navigation: start 9.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 6 of 17 in this chapter**
> 📍 Course step 172 of 579 · Current lesson 9.3
>
> **[Next → 9.3.1 Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes)**
>
> [← Previous · 9.2.2 Stratify when class proportions matter](../02-hold-out/02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.png)

<!-- learning-navigation: end 9.3 bottom -->
