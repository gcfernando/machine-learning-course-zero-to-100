<!-- node-id: 9.1; role: topic -->
# Give every split a declared job
<!-- learning-navigation: start 9.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 2 of 17 in this chapter**
> 📍 Course step 168 of 579 · Current lesson 9.1
>
> **[Next → 9.2 Create a holdout from the intended population](../02-hold-out/README.md#create-a-holdout-from-the-intended-population)**
>
> [← Previous · 9 Split data for the question you will answer](../README.md#split-data-for-the-question-you-will-answer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-1)

<!-- learning-navigation: end 9.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which records may choose the model? Training examples fit coefficients and preprocessing. Development or validation examples choose settings, stopping times and decisions. A final test estimates the frozen workflow on the population represented by that sampling design. The code counts six fitting records, two development records and two untouched test records. A small test provides imprecise evidence.

Calibration and threshold choice can require separate development partitions or valid cross-fitting. Opening final outcomes and then changing the workflow consumes that holdout for claims about the new workflow. Save IDs, roles, cutoffs and the decision log before fitting. A random seed makes an assignment reproducible but does not make an inappropriate boundary valid.

![Train IDs 0–5. Development IDs 6–7. Final IDs 8–9. Freeze choices before final test.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/figures/9.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.1.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/examples/9.1.py`.

```python
roles = {"train": list(range(6)), "development": [6,7], "test": [8,9]}
for role, ids in roles.items():
    print(role, len(ids))
assert set(roles["train"]).isdisjoint(roles["test"])
assert set(roles["development"]).isdisjoint(roles["test"])
```

Expected output

```text
train 6
development 2
test 2
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

**Reproducibility.** Save each observation's split assignment and the dataset digest. A seed alone cannot reproduce a split if the input ordering changes. Verify this by reversing the input order and comparing held-out IDs.

<a id="quiz-9-1"></a>

## Practical quiz

> [!TIP]
> Move record five from training to development. Report all counts and identify which data can choose a threshold. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.1.md) · [Fresh retry](practice/9.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 9.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 2 of 17 in this chapter**
> 📍 Course step 168 of 579 · Current lesson 9.1
>
> **[Next → 9.2 Create a holdout from the intended population](../02-hold-out/README.md#create-a-holdout-from-the-intended-population)**
>
> [← Previous · 9 Split data for the question you will answer](../README.md#split-data-for-the-question-you-will-answer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-1)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/figures/9.1.png)

<!-- learning-navigation: end 9.1 bottom -->
