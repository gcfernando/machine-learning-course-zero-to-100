<!-- node-id: 5.2; role: topic -->
# Collect data for a declared observation
<!-- learning-navigation: start 5.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 8 of 16 in this chapter**
> 📍 Course step 84 of 579 · Current lesson 5.2
>
> **[Next → 5.2.1 Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits)**
>
> [← Previous · 5.1.5 Draw the prediction and label timeline](../01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2)

<!-- learning-navigation: end 5.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which data can answer the question you have defined? For each order, collect its identifier, submission time, features known at submission, later delivery and any action taken. A table needs a contract stating one row's meaning, field types, units, allowed blanks and identity rules. The same number in two records does not make them duplicates.

Data collection includes choosing people or events to observe. Historical users who received a service may differ from future eligible users. Document who is absent and why. Preserve an immutable raw copy, then create checked derivatives with versioned lineage. Begin with a small sample you can inspect row by row. The next sections turn these ideas into concrete source, storage, labeling and quality decisions.

![Observation: submitted order. A has 2 items. B has 2 items. Two distinct IDs: retain both.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.py`.

```python
rows = [{"order_id": "A", "items": 2}, {"order_id": "B", "items": 2}]
ids = [row["order_id"] for row in rows]
print(len(rows), len(set(ids)))
assert len(ids) == len(set(ids))
```

Expected output

```text
2 2
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

**ETL and ELT.** For ETL, validate units and convert centimetres to metres before loading the analysis table. For ELT, load the raw snapshot first and transform it into a versioned analysis table afterward. Preserve enough provenance to reproduce a corrected conversion.

<a id="quiz-5-2"></a>

## Practical quiz

> [!TIP]
> Add a third row C with two items. Should it survive the identity check? Explain. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.md) · [Fresh retry](practice/5.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [5.2.1 Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md)
- [5.2.2 Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md)
- [5.2.3 Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md)
- [5.2.4 Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md)
- [5.2.5 Minimize data and control its use](05-minimize-data-and-control-its-use.md)
- [5.2.6 Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md)
- [5.2.7 Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md)
- [5.2.8 Join tables while keeping one row per order](08-join-tables-while-keeping-one-row-per-order.md)
<!-- learning-navigation: start 5.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 8 of 16 in this chapter**
> 📍 Course step 84 of 579 · Current lesson 5.2
>
> **[Next → 5.2.1 Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits)**
>
> [← Previous · 5.1.5 Draw the prediction and label timeline](../01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.png)

<!-- learning-navigation: end 5.2 bottom -->
