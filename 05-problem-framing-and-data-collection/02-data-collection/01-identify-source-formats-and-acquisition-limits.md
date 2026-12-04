<!-- node-id: 5.2.1; role: section -->
# Identify source formats and acquisition limits
<!-- learning-navigation: start 5.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 9 of 16 in this chapter**
> 📍 Course step 85 of 579 · Current lesson 5.2.1
>
> **[Next → 5.2.2 Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage)**
>
> [← Previous · 5.2 Collect data for a declared observation](README.md#collect-data-for-a-declared-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-1)

<!-- learning-navigation: end 5.2.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Where does a field come from? A CSV table is structured data with named columns. A JSON API response is semi-structured and may nest records. Notes, pictures and recorded calls are unstructured inputs whose useful representation needs another step. A sensor can provide a stream; a database can provide a dated snapshot. Vendors and public datasets can impose acquisition and reuse terms.

The mock API below returns two orders locally. Inspect its schema before converting it. For scraping, review site terms, permission and robots.txt before acquisition, and minimize request load. A robots directive expresses crawler guidance; it does not itself settle permission or copyright. This course's fictional fixtures require no live credentials or scraping.

![Mock API JSON. orders key contains list. Rows A=2, B=4. Extracted counts [2,4].](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.1.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.1.py`.

```python
import json
payload = '{"orders":[{"id":"A","items":2},{"id":"B","items":4}]}'
orders = json.loads(payload)["orders"]
assert all(set(row) == {"id", "items"} for row in orders)
print([row["items"] for row in orders])
```

Expected output

```text
[2, 4]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-2-1"></a>

## Practical quiz

> [!TIP]
> Change B to five items. Show the extracted list and explain which structure owns the rows. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.1.md) · [Fresh retry](practice/5.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 9 of 16 in this chapter**
> 📍 Course step 85 of 579 · Current lesson 5.2.1
>
> **[Next → 5.2.2 Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage)**
>
> [← Previous · 5.2 Collect data for a declared observation](README.md#collect-data-for-a-declared-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-1)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.1.png)

<!-- learning-navigation: end 5.2.1 bottom -->
