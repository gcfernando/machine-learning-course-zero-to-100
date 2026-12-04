<!-- node-id: 9.4.1; role: section -->
# Trace leakage through data and identities
<!-- learning-navigation: start 9.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 14 of 17 in this chapter**
> 📍 Course step 180 of 579 · Current lesson 9.4.1
>
> **[Next → 9.4.2 Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only)**
>
> [← Previous · 9.4 Recognize an unfair look at the answer](README.md#recognize-an-unfair-look-at-the-answer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-4-1)

<!-- learning-navigation: end 9.4.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

What can a duplicated customer reveal? A lookup stores one outcome per customer. If validation repeats those customers, this memorizer gets every answer right. A new customer lacks a lookup entry. This demonstrates that random rows can evaluate memorization while the desired claim concerns new identities.

Other leakage paths include targets embedded in outcome-derived columns, future aggregates, imputers learned from all records and feature selection using final labels. Tuning repeatedly on final scores is also contamination. Trace raw source, transformation and availability for each field. Legitimate repeated identities can remain within a declared cohort. Their presence across partitions must match the target population and dependence assumptions.

![Training lookup A0,B1. Same IDs: correct2/2. New C1,D0: correct1/2. Claims describe different populations.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.4.1.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/examples/9.4.1.py`.

```python
training = [("A",0),("B",1)]
lookup = dict(training)
seen_validation = [("A",0),("B",1)]
new_validation = [("C",1),("D",0)]
print("shared identities", sum(lookup.get(k,0)==y for k,y in seen_validation), "of", len(seen_validation))
print("new identities", sum(lookup.get(k,0)==y for k,y in new_validation), "of", len(new_validation))
```

Expected output

```text
shared identities 2 of 2
new identities 1 of 2
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-4-1"></a>

## Practical quiz

> [!TIP]
> Add training E=1 and validation E=1. Does this improve evidence for future new customers? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.4.1.md) · [Fresh retry](practice/9.4.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 14 of 17 in this chapter**
> 📍 Course step 180 of 579 · Current lesson 9.4.1
>
> **[Next → 9.4.2 Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only)**
>
> [← Previous · 9.4 Recognize an unfair look at the answer](README.md#recognize-an-unfair-look-at-the-answer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-4-1)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.1.png)

<!-- learning-navigation: end 9.4.1 bottom -->
