<!-- node-id: 1.2.2; role: section -->
# Select rows from a named table

**By the end of this unit, you can filter rows by channel while preserving the identities needed to recover their outcomes.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.2 Core Scientific Libraries](README.md#choose-a-tool-for-a-small-table) → 1.2.2 pandas and Polars

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.2.2 · pandas and Polars.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.2 · Core Scientific Libraries](README.md#choose-a-tool-for-a-small-table) introduces how to choose a Python library for reading a table, calculating a number or drawing a figure.

**Before you start.** A table organizes observations in rows and fields in columns. An array holds values in numbered positions. [Revisit 1.1 · Python for Machine Learning](../01-python-for-machine-learning/README.md#python-for-machine-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Select rows from a named table](#lesson-1-2-2-part-1) · [2. Work it out · Filter rows by channel while preserving the identities needed to recover their outcomes](#lesson-1-2-2-part-2) · [3. From the saved model to the browser](#lesson-1-2-2-part-3) · [Practice and answers](#lesson-1-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-1-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 1.2.2 / Steps 1–3 · Select rows from a named table</strong></p>

<a id="lesson-1-2-2-step-1"></a>

## 1. Introduction: build intuition

You want the two email calls from a mixed table and still need to tell which call got which outcome. You’ll select rows while preserving their identifiers.

<a id="lesson-1-2-2-step-2"></a>

## 2. What it is and why it matters

A DataFrame is a table with named columns. A filter applies a yes/no question to each row. Here the question is whether channel equals email. Both pandas and Polars can express the same condition.

<a id="lesson-1-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use labels to select named fields and positions for numerical operations. Check the names and order when moving from one representation to the other.

Use a named table for filtering, grouping and combining records. A short list is fine for a few already identified values. Keep a stable event ID when sorting or filtering because a row’s position can change.

<a id="lesson-1-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 1.2.2 / Steps 4–5 · Work it out · Filter rows by channel while preserving the identities needed to recover their outcomes</strong></p>

<a id="lesson-1-2-2-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The two email calls share one customer and the same contact count, but have different call IDs and outcomes. Dropping repeated-looking feature pairs would erase one real event. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If two retained rows both say email, what tells you which is which?

**Worked reasoning.** Keep their call IDs alongside the values. A new row number after filtering cannot identify the original event by itself.

Mark the email condition false, false, true, true. Keep the final two full rows. In `frame.loc[frame["channel"] == "email", "call_id"]` the first expression selects rows and the second names the column to read. The check returns both event IDs in source order.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.2.2**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    frame = pd.DataFrame(rows)
    print("1.2.2 selected IDs:", frame.loc[frame["channel"] == "email", "call_id"].tolist())

### Miniature worked example and further practice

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

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.2.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>(3, 2)</code> |
| Terminal · final line | <code>9</code> |

</details>

<a id="lesson-1-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 1.2.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

A filtered slice can help audit model errors by channel. Keep the original customer grouping and split assignments. Selecting rows from all four cohorts and fitting a replacement on that pooled table would leak future information. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Filtering a review table changes what the reviewer sees. It introduces no filter in the serving route. Either email record sends the same 1/email request and both receive the same estimate, independent of their DataFrame positions. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Mark the email condition false, false, true, true.

**Check your understanding.** Why keep call IDs after filtering?

**Try it.** Name the retained call IDs and use them to recover the two outcomes from the CSV.

[Check the shared-project answers](../shared-project-answers.md#answer-1-2-2)

<a id="quiz-1-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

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

**You’re ready to continue when you can filter rows by channel while preserving the identities needed to recover their outcomes** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.2.3 · Visualization Libraries](03-visualization-libraries.md#save-a-labeled-parcel-plot). There you will read two outcomes from a labeled plot and explain the limits of a two-point comparison.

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
