<!-- node-id: 5.2.2; role: section -->
# Keep version, metadata and lineage
<!-- learning-navigation: start 5.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 10 of 16 in this chapter**
> 📍 Course step 86 of 579 · Current lesson 5.2.2
>
> **[Next → 5.2.3 Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels)**
>
> [← Previous · 5.2.1 Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-2)

<!-- learning-navigation: end 5.2.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Could you identify the exact raw input used by an experiment? Record source, owner, collection date, units, row contract and a checksum. The checksum changes when file bytes change, including line endings. A versioned transformation links an immutable raw snapshot to a derived table. A catalog makes those records discoverable. A dataset datasheet records population, collection, uses and limits.

Local folders suit these small exercises. Object stores hold named blobs; relational databases support transactions and queries; warehouses organize analytics; lakes retain varied raw formats; lakehouses add managed table structures over lake storage. DVC can track data artifacts alongside code, lakeFS versions object-store data, and Delta Lake supplies versioned table transactions. Tool choice depends on access, scale and update semantics. A copied filename alone does not establish lineage.

![Raw snapshot version v1. Source and owner recorded. SHA256 of raw bytes. Derived version links back to v1.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.2.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.2.py`.

```python
import hashlib
raw = b"id,items\nA,2\n"
metadata = {"source": "synthetic-v1", "owner": "course", "rows": 1,
            "sha256": hashlib.sha256(raw).hexdigest()}
print(metadata["source"], metadata["rows"])
print(hashlib.sha256(raw).hexdigest() == metadata["sha256"])
print(hashlib.sha256(raw.replace(b"A,2", b"A,3")).hexdigest() == metadata["sha256"])
```

Expected output

```text
synthetic-v1 1
True
False
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-2-2"></a>

## Practical quiz

> [!TIP]
> Change the derived count to four. Does it retain the original raw checksum? Explain what record should connect the two. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.2.md) · [Fresh retry](practice/5.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 10 of 16 in this chapter**
> 📍 Course step 86 of 579 · Current lesson 5.2.2
>
> **[Next → 5.2.3 Write annotation rules before collecting labels](03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels)**
>
> [← Previous · 5.2.1 Identify source formats and acquisition limits](01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-2)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.2.png)

<!-- learning-navigation: end 5.2.2 bottom -->
