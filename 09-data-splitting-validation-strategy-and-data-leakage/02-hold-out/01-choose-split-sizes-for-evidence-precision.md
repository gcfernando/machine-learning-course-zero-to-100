<!-- node-id: 9.2.1; role: section -->
# Choose split sizes for evidence precision
<!-- learning-navigation: start 9.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 4 of 17 in this chapter**
> 📍 Course step 170 of 579 · Current lesson 9.2.1
>
> **[Next → 9.2.2 Stratify when class proportions matter](02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter)**
>
> [← Previous · 9.2 Create a holdout from the intended population](README.md#create-a-holdout-from-the-intended-population)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-2-1)

<!-- learning-navigation: end 9.2.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

How many final cases are enough? Eight of ten records may train and two may test, but one error changes the observed test error by fifty percentage points. Two hundred final cases give much smaller per-case jumps. Ratios such as 80/20,70/20/10 or60/20/20 are conventions. Pick a design with enough labels, groups and rare outcomes to measure the important metrics.

On a million observations, one percent can still provide ten thousand final cases. Correlations reduce the information compared with independent cases, and groups or time horizons must remain valid even if they make the split sizes uneven. State the denominator and uncertainty rather than relying on a percentage alone.

![Total 100 observations. Train60; develop20; final20. One error /20. Rate changes 5 percentage points.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.2.1.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/examples/9.2.1.py`.

```python
total = 100
counts = [int(total*.6), int(total*.2)]
counts.append(total-sum(counts))
print(counts)
print("one final error changes rate by", 100/counts[-1], "percentage points")
```

Expected output

```text
[60, 20, 20]
one final error changes rate by 5.0 percentage points
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-2-1"></a>

## Practical quiz

> [!TIP]
> Use total=1000. Report counts and the effect of one extra final error. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.2.1.md) · [Fresh retry](practice/9.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 4 of 17 in this chapter**
> 📍 Course step 170 of 579 · Current lesson 9.2.1
>
> **[Next → 9.2.2 Stratify when class proportions matter](02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter)**
>
> [← Previous · 9.2 Create a holdout from the intended population](README.md#create-a-holdout-from-the-intended-population)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-2-1)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.1.png)

<!-- learning-navigation: end 9.2.1 bottom -->
