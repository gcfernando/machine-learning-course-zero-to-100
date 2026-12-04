<!-- node-id: 9.3.4; role: section -->
# Choose the partition for your deployment claim
<!-- learning-navigation: start 9.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 10 of 17 in this chapter**
> 📍 Course step 176 of 579 · Current lesson 9.3.4
>
> **[Next → 9.3.5 Distinguish future existing and new customers](05-distinguish-future-existing-and-new-customers.md#distinguish-future-existing-and-new-customers)**
>
> [← Previous · 9.3.3 Keep candidate selection inside nested validation](03-keep-candidate-selection-inside-nested-validation.md#keep-candidate-selection-inside-nested-validation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3-4)

<!-- learning-navigation: end 9.3.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which claim does a split support? Six records contain customers A,A,B,B,C,C on days one through six in regions North,North,Center,Center,South,South. A random alternating split contains every customer on both sides. A group split holding out C tests a new customer. A temporal cutoff at day four also holds out C here, but this agreement is a coincidence of the fixture. A spatial South holdout tests a new region.

Save the exact IDs and reasons. A two-day outcome window for a day-four observation reaches day six, so training through day four is invalid for a day-five cutoff unless the outcome has already matured under the actual contract. Apply purging from dates and intervals. Avoid choosing a favorable split after seeing scores.

![Alternating rows share A,B,C. New region: hold South. Future cutoff day5. Mature training days1,2.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.4.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.4.py`.

```python
rows = [(1,"A","North"),(2,"A","North"),(3,"B","Center"),(4,"B","Center"),(5,"C","South"),(6,"C","South")]
random_train = rows[::2]
random_valid = rows[1::2]
print("random shared", sorted({r[1] for r in random_train} & {r[1] for r in random_valid}))
cutoff = 5
train = [r for r in rows if r[0]+2 < cutoff]
valid = [r for r in rows if r[0] >= cutoff]
print("mature train days", [r[0] for r in train])
print("future days", [r[0] for r in valid])
```

Expected output

```text
random shared ['A', 'B', 'C']
mature train days [1, 2]
future days [5, 6]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-3-4"></a>

## Practical quiz

> [!TIP]
> Use cutoff six. Which training days have a two-day label window ending strictly before cutoff? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.4.md) · [Fresh retry](practice/9.3.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 10 of 17 in this chapter**
> 📍 Course step 176 of 579 · Current lesson 9.3.4
>
> **[Next → 9.3.5 Distinguish future existing and new customers](05-distinguish-future-existing-and-new-customers.md#distinguish-future-existing-and-new-customers)**
>
> [← Previous · 9.3.3 Keep candidate selection inside nested validation](03-keep-candidate-selection-inside-nested-validation.md#keep-candidate-selection-inside-nested-validation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3-4)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.4.png)

<!-- learning-navigation: end 9.3.4 bottom -->
