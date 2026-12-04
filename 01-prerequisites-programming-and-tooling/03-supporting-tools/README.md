<!-- node-id: 1.3; role: topic -->
# Move a record between representations
<!-- learning-navigation: start 1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 12 of 17 in this chapter**
> 📍 Course step 20 of 579 · Current lesson 1.3
>
> **[Next → 1.3.1 Record the environment that runs your code](01-development-environment.md#record-the-environment-that-runs-your-code)**
>
> [← Previous · 1.2.5 Trace shape, ownership and memory](../02-core-scientific-libraries/05-array-and-table-operations.md#trace-shape-ownership-and-memory)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-3)

<!-- learning-navigation: end 1.3 top -->

[Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

Will a saved record keep its name and count? You need dictionaries and strings from §1.1.1. A representation is the way information is written. In memory a Python dictionary maps field names to values. To exchange it as text, choose a documented format and read it back.

The record has van A and two parcels. Count the fields, van and parcels, to get two. Saving both lets another program recognize the row. Serialization means turning in-memory values into a stored or transmitted representation. Deserialization reads that representation back.

![Python record = van A, parcels 2; Field names = van, parcels; JSON text carries the two named values; Loaded parcels = 2.](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1-3.png)

Read the boxes from top to bottom. Loaded parcels = 2 is the result to check. The labels above preserve the input names and units.

## Run and inspect

Use the course folder as your working directory. Save or open [examples/1-3.py](examples/1-3.py). Run `python 01-prerequisites-programming-and-tooling/03-supporting-tools/examples/1-3.py`.

```python
import json
record = {"van": "A", "parcels": 2}
text = json.dumps(record, sort_keys=True)
loaded = json.loads(text)
print(text)
print(loaded["parcels"])
```

The expected terminal output is

```text
{"parcels": 2, "van": "A"}
2
```

dumps produces JSON text and loads reads JSON text. sort_keys gives a stable field order for display. Square brackets select the named field. Inspect text to see quotation marks around names and text values. The count remains a number. Change the van to B and count to 3, then check both fields. JSONDecodeError means the text violates JSON syntax. Restore the exact quoted keys and braces. Later sections check file schemas and compare the loaded records.

<a id="quiz-1-3"></a>

## Practical quiz

> [!TIP]
> Exchange the record van C with six parcels. Print the JSON text and the loaded count. Explain which value stays numeric.

Attempt it before opening the answer. Produce the requested values and explain their meaning.

<details><summary><strong>Optional hint</strong></summary>

Use the number 6 without quotation marks in the Python dictionary.

</details>

[Worked answer](solutions/1-3.md) · [Fresh retry](practice/1-3.md)

You are ready when your values agree with the answer and you can explain each unit or status. If a step needed help, revisit this worked example and try the fresh retry before opening its answer.

[Sources and verified scope](../../docs/chapter-one-tools-sources.md)


The JSON, SQL and data-exchange examples use Python's standard library. The revision example also needs the Git executable on your command path. Work through the listed sections in order.


[Development environment](01-development-environment.md) · [Compute environments](04-compute-environments.md)

[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 12 of 17 in this chapter**
> 📍 Course step 20 of 579 · Current lesson 1.3
>
> **[Next → 1.3.1 Record the environment that runs your code](01-development-environment.md#record-the-environment-that-runs-your-code)**
>
> [← Previous · 1.2.5 Trace shape, ownership and memory](../02-core-scientific-libraries/05-array-and-table-operations.md#trace-shape-ownership-and-memory)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-3)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1-3.png)

<!-- learning-navigation: end 1.3 bottom -->
