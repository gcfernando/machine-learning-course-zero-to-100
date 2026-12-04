<!-- node-id: 1.3.3; role: section -->
# Ask a small database for totals
<!-- learning-navigation: start 1.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 15 of 17 in this chapter**
> 📍 Course step 23 of 579 · Current lesson 1.3.3
>
> **[Next → 1.3.4 Estimate a computation before choosing hardware](04-compute-environments.md#estimate-a-computation-before-choosing-hardware)**
>
> [← Previous · 1.3.2 Use Git status to identify changed and untracked files](02-version-control.md#inspect-a-saved-revision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-3-3)

<!-- learning-navigation: end 1.3.3 top -->

[Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

How many parcels did each van carry across its trips? You need tables, rows and addition. SQL is a language for asking a database for rows and calculations. SQLite lets this example use a database held in memory.

Two A trips carried two and three parcels. One B trip carried four. Add A's counts to get five. B's total stays four. Grouping by van asks for one result per name. The input has three trip rows and the answer has two van rows.

![Trip inputs = A 2, A 3, B 4 parcels; A total = 2 + 3 = 5 parcels; B total = 4 parcels; Query result rows = A 5, B 4.](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1-3-3.png)

Read the boxes from top to bottom. Query result rows = A 5, B 4 is the result to check. The labels above preserve the input names and units.

## Run and inspect

Use the course folder as your working directory. Save or open [examples/1-3-3.py](examples/1-3-3.py). Run `python 01-prerequisites-programming-and-tooling/03-supporting-tools/examples/1-3-3.py`.

```python
import sqlite3
connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE trips (van TEXT, parcels INTEGER)")
connection.executemany("INSERT INTO trips VALUES (?, ?)", [("A", 2), ("A", 3), ("B", 4)])
rows = connection.execute("SELECT van, SUM(parcels) FROM trips GROUP BY van ORDER BY van").fetchall()
connection.close()
print(rows)
```

The expected terminal output is

```text
[('A', 5), ('B', 4)]
```

connect opens a database. :memory: holds it temporarily. CREATE TABLE declares two columns. executemany inserts each input tuple using question-mark placeholders for values. SELECT chooses result fields, SUM adds counts, GROUP BY gathers equal names and ORDER BY makes display order explicit. fetchall returns the result rows as a list. close releases the connection. Change B's count to 6 to see its total become six. A SQL error naming a missing column means the query and CREATE TABLE disagree. Joins, window functions, CTEs and non-CSV storage demonstrations remain pending.

## Follow joins and window calculations before exchanging files

A relational database uses tables with key and constraint rules. The small vans table permits only one name per van. The left join keeps every trip. A common table expression, introduced by WITH, names an intermediate query. The window sum runs through each van's days while retaining individual trip rows, so A has running totals two then six and B has three. GROUP BY instead returns one aggregate row per group. A NoSQL store might organize documents, keys, columns or graphs with different query and consistency contracts. A data warehouse is an analytical system organized to query many records and often combines historical sources. CSV is a text table, JSON represents nested values, Parquet stores columns with typed metadata, and Avro stores records under a schema. This script checks actual Parquet and Avro round trips. Storage format does not supply every business constraint, so validate the meanings and units after reading.

Save or open [sql_extensions.py](examples/sql_extensions.py) and run `python 01-prerequisites-programming-and-tooling/03-supporting-tools/examples/sql_extensions.py` from the course folder.

```python
import sqlite3
from pathlib import Path
import tempfile
import pandas as pd
from fastavro import writer, reader

db = sqlite3.connect(":memory:")
db.execute("create table trips (van text, day integer, parcels integer)")
db.executemany("insert into trips values (?,?,?)", [("A",1,2),("A",2,4),("B",1,3)])
db.execute("create table vans (van text primary key, zone text)")
db.executemany("insert into vans values (?,?)",[("A","north"),("B","south")])
sql = "with daily as (select trips.van, day, parcels, zone from trips left join vans on trips.van=vans.van) select van, day, zone, sum(parcels) over (partition by van order by day rows unbounded preceding) as running from daily order by van,day"
print(db.execute(sql).fetchall())
db.close()
rows = [{"van":"A","parcels":2},{"van":"B","parcels":3}]
schema = {"type":"record","name":"Trip","fields":[{"name":"van","type":"string"},{"name":"parcels","type":"long"}]}
with tempfile.TemporaryDirectory() as folder:
    parquet = Path(folder) / "trips.parquet"
    pd.DataFrame(rows).to_parquet(parquet, index=False)
    assert pd.read_parquet(parquet).to_dict("records") == rows
    avro = Path(folder) / "trips.avro"
    with avro.open("wb") as stream:
        writer(stream, schema, rows)
    with avro.open("rb") as stream:
        assert list(reader(stream)) == rows
print("Parquet and Avro round trips match")
```

**Guided change.** Change A's second count to five. Predict the running totals and run. [Check your answer](solutions/sql_extensions.md).

<a id="quiz-1-3-3"></a>

## Practical quiz

> [!TIP]
> Insert C trips with four and six parcels and one D trip with three. Report the grouped result and explain why it has fewer rows than the input.

Attempt it before opening the answer. Produce the requested values and explain their meaning.

<details><summary><strong>Optional hint</strong></summary>

Add only trips with the same van name.

</details>

[Worked answer](solutions/1-3-3.md) · [Fresh retry](practice/1-3-3.md)

You are ready when your values agree with the answer and you can explain each unit or status. If a step needed help, revisit this worked example and try the fresh retry before opening its answer.

[Sources and verified scope](../../docs/chapter-one-tools-sources.md)


[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 15 of 17 in this chapter**
> 📍 Course step 23 of 579 · Current lesson 1.3.3
>
> **[Next → 1.3.4 Estimate a computation before choosing hardware](04-compute-environments.md#estimate-a-computation-before-choosing-hardware)**
>
> [← Previous · 1.3.2 Use Git status to identify changed and untracked files](02-version-control.md#inspect-a-saved-revision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-3-3)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1-3-3.png)

<!-- learning-navigation: end 1.3.3 bottom -->
