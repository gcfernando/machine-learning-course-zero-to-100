<!-- node-id: 25.3; role: topic -->
# Keep online and historical features consistent
<!-- learning-navigation: start 25.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 4 of 7 in this chapter**
> 📍 Course step 419 of 579 · Current lesson 25.3
>
> **[Next → 25.4 Specify reliability,cost and ownership](../04-service-requirements/README.md#specify-reliabilitycost-and-ownership)**
>
> [← Previous · 25.2 Choose batch,online or streaming by the deadline](../02-patterns/README.md#choose-batchonline-or-streaming-by-the-deadline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-3)

<!-- learning-navigation: end 25.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which feature value did training use at a historical cutoff? An offline store supports point-in-time reconstruction. An online store serves recent values quickly. A feature store helps manage definitions and retrieval,but the project still owns arrival-time semantics,late events,units and entity contracts. Warehouses support analytics;lakes retain varied raw objects;lakehouses add managed table structures such as Delta Lake or Iceberg.

ETL transforms before loading;ELT loads before downstream transformation. Spark can process batches,while Kafka/Flink-style systems support logs and stream processing. Embedding stores index vectors with metadata and access rules. Preserve lineage from raw data to feature definition and artifact version. A historical value unavailable by arrival time must remain excluded even if its event time is earlier.

![Feature event8,arrival9,value2. Feature event9,arrival12,value5. Cutoff10 excludes late arrival. Historical feature2.](../../assets/figures/25-machine-learning-system-design/03-data-infrastructure/figures/25.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.3.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/03-data-infrastructure/examples/25.3.py`.

```python
cutoff = 10
records = [{"event":8,"arrival":9,"value":2}, {"event":9,"arrival":12,"value":5}]
known = [r for r in records if r["event"]<=cutoff and r["arrival"]<=cutoff]
selected = max(known,key=lambda r:r["event"])
print(selected["value"])
```

Expected output

```text
2
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-25-3"></a>

## Practical quiz

> [!TIP]
> Use cutoff12. Which value is eligible and selected? Explain the sort. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.3.md) · [Fresh retry](practice/25.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 25.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 4 of 7 in this chapter**
> 📍 Course step 419 of 579 · Current lesson 25.3
>
> **[Next → 25.4 Specify reliability,cost and ownership](../04-service-requirements/README.md#specify-reliabilitycost-and-ownership)**
>
> [← Previous · 25.2 Choose batch,online or streaming by the deadline](../02-patterns/README.md#choose-batchonline-or-streaming-by-the-deadline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-3)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/03-data-infrastructure/figures/25.3.png)

<!-- learning-navigation: end 25.3 bottom -->
