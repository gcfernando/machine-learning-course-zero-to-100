<!-- node-id: 5.2.4; role: section -->
# Audit quality beyond missing cells
<!-- learning-navigation: start 5.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 12 of 16 in this chapter**
> 📍 Course step 88 of 579 · Current lesson 5.2.4
>
> **[Next → 5.2.5 Minimize data and control its use](05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use)**
>
> [← Previous · 5.2.3 Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-4)

<!-- learning-navigation: end 5.2.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Is a complete table accurate? A count of minus one is present but invalid for this contract. Two records can disagree about a unit. A stale address can be validly formatted yet inaccurate today. Quality includes accuracy, completeness, consistency, timeliness, validity and uniqueness. Report these dimensions separately because one high percentage can conceal a serious failure.

Representativeness asks whether observations cover the deployment population. If rural orders are absent, perfect checks on urban data say little about rural service. Count rare cases and document acquisition costs before claiming adequate coverage. Verify field values against sources when accuracy matters; a type check alone can only establish conformance.

![4 raw reports. 1 missing count. 1 negative count. 1 repeated ID.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.4.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.4.py`.

```python
rows = [("A", 2), ("B", None), ("C", -1), ("A", 2)]
print("raw", len(rows))
print("missing", sum(value is None for key,value in rows))
print("invalid", sum(value is not None and value < 0 for key,value in rows))
print("repeated IDs", len(rows)-len({key for key,value in rows}))
```

Expected output

```text
raw 4
missing 1
invalid 1
repeated IDs 1
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-2-4"></a>

## Practical quiz

> [!TIP]
> Add D=0. Report raw, missing, invalid and repeated IDs. Explain the zero. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.4.md) · [Fresh retry](practice/5.2.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 12 of 16 in this chapter**
> 📍 Course step 88 of 579 · Current lesson 5.2.4
>
> **[Next → 5.2.5 Minimize data and control its use](05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use)**
>
> [← Previous · 5.2.3 Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-4)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.4.png)

<!-- learning-navigation: end 5.2.4 bottom -->
