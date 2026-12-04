<!-- node-id: 9.3.2; role: section -->
# Respect group and time structure
<!-- learning-navigation: start 9.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 8 of 17 in this chapter**
> 📍 Course step 174 of 579 · Current lesson 9.3.2
>
> **[Next → 9.3.3 Keep candidate selection inside nested validation](03-keep-candidate-selection-inside-nested-validation.md#keep-candidate-selection-inside-nested-validation)**
>
> [← Previous · 9.3.1 Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3-2)

<!-- learning-navigation: end 9.3.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can the same customer appear on both sides? For a new-customer claim, all records of a customer must stay in one partition. GroupKFold assigns complete groups to folds. For future predictions, train before validation in time. Where label windows overlap, purge training observations whose outcome windows reach validation; an embargo can leave an additional gap.

Spatial folds hold out regions or separated blocks when nearby observations share conditions. Random nearby points can overstate transfer to a new area. Group, time and space answer different questions; combining them can reduce available rows. Assert the required boundaries and label maturity directly instead of relying only on a splitter name.

![Groups A,A,B,B,C,C. Hold complete customers. Train before validation. Purge unmatured outcome windows.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.2.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.2.py`.

```python
from sklearn.model_selection import GroupKFold, TimeSeriesSplit
groups = ["A","A","B","B","C","C"]
for train, valid in GroupKFold(n_splits=3).split(range(6),groups=groups):
    assert {groups[i] for i in train}.isdisjoint(groups[i] for i in valid)
    print("groups", len(train), len(valid))
for train, valid in TimeSeriesSplit(n_splits=2, gap=1).split(range(6)):
    assert max(train)+1 < min(valid)
    print("time", train.tolist(), valid.tolist())
```

Expected output

```text
groups 4 2
groups 4 2
groups 4 2
time [0] [2, 3]
time [0, 1, 2] [4, 5]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-3-2"></a>

## Practical quiz

> [!TIP]
> Use gap=0 in the temporal splitter. Explain why time order alone does not ensure a seven-day label window matures. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.2.md) · [Fresh retry](practice/9.3.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 8 of 17 in this chapter**
> 📍 Course step 174 of 579 · Current lesson 9.3.2
>
> **[Next → 9.3.3 Keep candidate selection inside nested validation](03-keep-candidate-selection-inside-nested-validation.md#keep-candidate-selection-inside-nested-validation)**
>
> [← Previous · 9.3.1 Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3-2)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.2.png)

<!-- learning-navigation: end 9.3.2 bottom -->
