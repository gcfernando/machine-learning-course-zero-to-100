<!-- node-id: 9.2.2; role: section -->
# Stratify when class proportions matter
<!-- learning-navigation: start 9.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 5 of 17 in this chapter**
> 📍 Course step 171 of 579 · Current lesson 9.2.2
>
> **[Next → 9.3 Rotate development folds while preserving the contract](../03-cross-validation/README.md#rotate-development-folds-while-preserving-the-contract)**
>
> [← Previous · 9.2.1 Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-2-2)

<!-- learning-navigation: end 9.2.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Will a rare positive appear in both partitions? Stratified sampling divides each class across train and evaluation while preserving proportions as closely as integer counts allow. With eight negatives and four positives, a six-record evaluation can contain four negatives and two positives. Check the actual counts and each group's identity.

Stratification cannot create enough rare cases when there are only one or two, and it does not repair group or temporal leakage. A future cohort can legitimately have different prevalence. For grouped data use a method respecting both requirements when feasible. Evaluate under the actual deployment class mix even if fitting uses resampling.

![12 labels: 8 no,4 yes. Stratified half split. Each half: 4 no,2 yes. Check groups and time separately.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.2.2.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/examples/9.2.2.py`.

```python
from sklearn.model_selection import train_test_split
from collections import Counter
y = [0]*8 + [1]*4
train, test = train_test_split(list(range(12)), test_size=6, stratify=y, random_state=7)
print(Counter(y[i] for i in train))
print(Counter(y[i] for i in test))
```

Expected output

```text
Counter({0: 4, 1: 2})
Counter({0: 4, 1: 2})
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-2-2"></a>

## Practical quiz

> [!TIP]
> Use test_size three. Predict class counts in the test and remaining fitting records. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.2.2.md) · [Fresh retry](practice/9.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 5 of 17 in this chapter**
> 📍 Course step 171 of 579 · Current lesson 9.2.2
>
> **[Next → 9.3 Rotate development folds while preserving the contract](../03-cross-validation/README.md#rotate-development-folds-while-preserving-the-contract)**
>
> [← Previous · 9.2.1 Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-2-2)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.2.png)

<!-- learning-navigation: end 9.2.2 bottom -->
