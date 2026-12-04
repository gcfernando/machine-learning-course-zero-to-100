<!-- node-id: 1.2.2; role: section -->
# Select rows from a named table
<!-- learning-navigation: start 1.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 8 of 17 in this chapter**
> 📍 Course step 16 of 579 · Current lesson 1.2.2
>
> **[Next → 1.2.3 Create axes with correct units and input values](03-visualization-libraries.md#save-a-labeled-parcel-plot)**
>
> [← Previous · 1.2.1 Index a numerical array and interpret its shape](01-numpy.md#read-an-array-by-row-and-column)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-2-2)

<!-- learning-navigation: end 1.2.2 top -->

[Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

Which van carried at least four parcels? You need the array lesson and comparisons from §1.1.1. A pandas DataFrame is a table with named columns. A Series is one column with its row labels.

The table contains A with two parcels, B with five and C with four. Compare each count with four. A fails, B qualifies, and C qualifies because four equals the cutoff. The selected rows must retain names B and C. Comparing the counts while forgetting the row names can attach a result to the wrong van.

![A = 2 parcels, below cutoff 4; B = 5 parcels, qualifies; C = 4 parcels, qualifies; Selected names = B, C.](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2-2.png)

Read the boxes from top to bottom. Selected names = B, C is the result to check. The labels above preserve the input names and units.

## Run and inspect

Use the course folder as your working directory. Save or open [examples/1-2-2.py](examples/1-2-2.py). Run `python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/1-2-2.py`.

```python
import pandas as pd
table = pd.DataFrame({"van": ["A", "B", "C"], "parcels": [2, 5, 4]})
print(table.shape)
selected = table[table["parcels"] >= 4]
print(selected["van"].tolist())
print(selected["parcels"].sum())
```

The expected terminal output is

```text
(3, 2)
['B', 'C']
9
```

DataFrame receives a dictionary. Its keys name columns and each list supplies values in row order. table["parcels"] selects the count Series. The comparison builds one True or False per row, and the outer brackets keep True rows. sum adds the selected parcel counts. Inspect selected by adding print(selected). Change the cutoff to 5 to retain B alone with five parcels. A KeyError means the quoted column name differs from the saved header. Polars provides another table representation, including deferred query execution. The extension below executes a Polars query and checks joins, reshaping and missing values in the same small table.

## Group, join and reshape a table with a declared blank policy

These three records describe van-days. Strip removes outside spaces and upper makes one spelling for A. Parse dates with an explicit format. Here a blank count is explicitly defined as zero completed trips by the source contract. A missing indicator preserves that fact. In a prediction project a learned replacement must be fitted on its permitted training rows. Grouping by van sums A's 2+4 to six and B's zero to zero. A lookup needs one row per van. The many-to-one assertion rejects repeated directory keys before they multiply reports. Check missing keys separately because libraries differ on null-key matching. Pivot moves dates into columns, and melt moves them back into rows; missing combinations stay missing. A Series is one labeled column and a DataFrame is a table. Polars stores column-oriented data and its lazy plan waits for collect, letting the engine optimize the requested operations. Performance depends on data and work, so benchmark before choosing a library.

Save or open [table_extensions.py](examples/table_extensions.py) and run `python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/table_extensions.py` from the course folder.

```python
import pandas as pd
import polars as pl
raw = pd.DataFrame({"van": [" a ", "B", "a"], "day": ["2026-01-01", "2026-01-01", "2026-01-02"], "count": [2, None, 4]})
raw["van"] = raw["van"].str.strip().str.upper()
raw["day"] = pd.to_datetime(raw["day"], format="%Y-%m-%d")
raw["missing"] = raw["count"].isna()
raw["count"] = raw["count"].fillna(0)
print(raw.groupby("van", sort=True)["count"].sum().to_dict())
lookup = pd.DataFrame({"van": ["A", "B"], "zone": ["north", "south"]})
joined = raw.merge(lookup, on="van", how="left", validate="many_to_one", indicator=True)
print(joined["_merge"].astype(str).tolist())
wide = raw.pivot(index="van", columns="day", values="count")
print(wide.shape, wide.melt(ignore_index=False).shape)
lazy = pl.DataFrame({"van": ["A", "B", "A"], "count": [2, 0, 4]}).lazy()
result = lazy.group_by("van").agg(pl.col("count").sum()).sort("van").collect()
print(result.to_dict(as_series=False))
```

**Guided change.** Change the final count from 4 to 7 in both tables. Predict both grouped outputs. Add a second lookup row for A and explain the rejection. [Check your answer](solutions/table_extensions.md).

<a id="quiz-1-2-2"></a>

## Practical quiz

> [!TIP]
> Use vans D, E and F with counts 3, 7 and 5. Keep counts at least five. Print table shape, selected names and selected total.

Attempt it before opening the answer. Produce the requested values and explain their meaning.

<details><summary><strong>Optional hint</strong></summary>

Five itself qualifies. Retain the names and counts together.

</details>

[Worked answer](solutions/1-2-2.md) · [Fresh retry](practice/1-2-2.md)

You are ready when your values agree with the answer and you can explain each unit or status. If a step needed help, revisit this worked example and try the fresh retry before opening its answer.

[Sources and verified scope](../../docs/chapter-one-tools-sources.md)


[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 8 of 17 in this chapter**
> 📍 Course step 16 of 579 · Current lesson 1.2.2
>
> **[Next → 1.2.3 Create axes with correct units and input values](03-visualization-libraries.md#save-a-labeled-parcel-plot)**
>
> [← Previous · 1.2.1 Index a numerical array and interpret its shape](01-numpy.md#read-an-array-by-row-and-column)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-2-2)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2-2.png)

<!-- learning-navigation: end 1.2.2 bottom -->
