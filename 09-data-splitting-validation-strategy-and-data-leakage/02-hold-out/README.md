<!-- node-id: 9.2; role: topic -->
# Create a holdout from the intended population
<!-- learning-navigation: start 9.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 3 of 17 in this chapter**
> 📍 Course step 169 of 579 · Current lesson 9.2
>
> **[Next → 9.2.1 Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision)**
>
> [← Previous · 9.1 Give every split a declared job](../01-purpose-of-splits/README.md#give-every-split-a-declared-job)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-2)

<!-- learning-navigation: end 9.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

What does a held-out record represent? For exchangeable independent orders, sample a holdout using a recorded random seed. If the deployment question concerns future months or new customers, use those boundaries instead. One customer's correlated orders or overlapping time windows can make random rows overstate independence. Split before inspecting outcomes for modeling choices.

Retain immutable IDs for the raw observations. Check there is no overlap or omitted eligible row. A train/test split alone leaves no independent development set for repeated choice. For small data, cross-validation on development can use records efficiently while the final holdout stays outside all decisions.

![10 eligible independent orders. Recorded seed 7. 8 fitting, 2 final. Assert disjoint IDs and coverage.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.2.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/examples/9.2.py`.

```python
from sklearn.model_selection import train_test_split
ids = list(range(10))
train, test = train_test_split(ids, test_size=2, random_state=7)
print(sorted(train), sorted(test))
assert set(train).isdisjoint(test)
assert set(train) | set(test) == set(ids)
```

Expected output

```text
[0, 1, 2, 3, 4, 6, 7, 9] [5, 8]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-2"></a>

## Practical quiz

> [!TIP]
> Change test_size to three. Check overlap and coverage, then explain which population assumption a random split requires. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.2.md) · [Fresh retry](practice/9.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [9.2.1 Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md)
- [9.2.2 Stratify when class proportions matter](02-stratify-when-class-proportions-matter.md)
<!-- learning-navigation: start 9.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 3 of 17 in this chapter**
> 📍 Course step 169 of 579 · Current lesson 9.2
>
> **[Next → 9.2.1 Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision)**
>
> [← Previous · 9.1 Give every split a declared job](../01-purpose-of-splits/README.md#give-every-split-a-declared-job)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-2)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.png)

<!-- learning-navigation: end 9.2 bottom -->
