<!-- node-id: 5.2.6; role: section -->
# Build a dataset as it existed at prediction time
<!-- learning-navigation: start 5.2.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 14 of 16 in this chapter**
> 📍 Course step 90 of 579 · Current lesson 5.2.6
>
> **[Next → 5.2.7 Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage)**
>
> [← Previous · 5.2.5 Minimize data and control its use](05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-6)

<!-- learning-navigation: end 5.2.6 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which price could a model know on day ten? A price event dated day eight arrives on day twelve. Although the event is earlier than prediction, the record was unavailable. A price dated day nine that arrived day nine is eligible. An as-of join selects the latest eligible event for each entity at the cutoff. Check event and arrival time, key, time zone and feature version.

Idempotent ingestion recognizes an already processed event ID and payload so a retry does not duplicate it. A repeated ID with changed bytes is a conflict or revision requiring an explicit rule. Preserve lineage and versions. Labels can arrive late or be revised after adjudication. Keep original prediction-time features frozen and report evaluation as of a declared label snapshot. The pre-call project requires labels to mature before later cohorts are used.

![Prediction cutoff day 10. p1 event 8, arrival 12: exclude. p2 event 9, arrival 9: include. Latest eligible price 110.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.6.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.6.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.6.py`.

```python
cutoff = 10
prices = [("p1", 8, 12, 100), ("p2", 9, 9, 110)]
eligible = [row for row in prices if row[1] <= cutoff and row[2] <= cutoff]
latest = max(eligible, key=lambda row: row[1])
print(latest[0], latest[3])
seen = {}
for event in [prices[1], prices[1]]:
    if event[0] in seen:
        assert seen[event[0]] == event
    seen[event[0]] = event
print("unique ingested", len(seen))
```

Expected output

```text
p2 110
unique ingested 1
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-2-6"></a>

## Practical quiz

> [!TIP]
> Move cutoff to day twelve. Which event supplies the latest event-time price? Explain why arrival order differs. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.6.md) · [Fresh retry](practice/5.2.6.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.2.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 14 of 16 in this chapter**
> 📍 Course step 90 of 579 · Current lesson 5.2.6
>
> **[Next → 5.2.7 Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage)**
>
> [← Previous · 5.2.5 Minimize data and control its use](05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-6)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.6.png)

<!-- learning-navigation: end 5.2.6 bottom -->
