<!-- node-id: 1.3.3; role: section -->
# Ask a small database for totals

**By the end of this unit, you can count events and positive outcomes within one group of a table.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.3 Supporting Tools](README.md#move-a-record-between-representations) → 1.3.3 Data Access

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.3.3 · Data Access.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.3 · Supporting Tools](README.md#move-a-record-between-representations) introduces how to turn a raw row into a request that can be exchanged between programs.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Ask a small database for totals](#lesson-1-3-3-part-1) · [2. Work it out · Count events and positive outcomes within one group of a table](#lesson-1-3-3-part-2) · [3. From the saved model to the browser](#lesson-1-3-3-part-3) · [Practice and answers](#lesson-1-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-1-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 1.3.3 / Steps 1–3 · Ask a small database for totals</strong></p>

<a id="lesson-1-3-3-step-1"></a>

## 1. Introduction: build intuition

You ask for “calls by channel” and receive the number 1 for email. Did that mean calls, customers or subscriptions? You’ll make a database report say which quantity each column counts.

<a id="lesson-1-3-3-step-2"></a>

## 2. What it is and why it matters

SQL is a language for asking questions of tables. Grouping collects rows with the same key. `COUNT(*)` counts events, and `SUM(outcome)` adds the 0/1 outcomes to count positives. SQLite runs this query locally.

<a id="lesson-1-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

Use a grouped query for one summary per channel. Keep event-level rows for an audit or a prediction request. Joining another table with more than one matching row per event could multiply records and inflate both counts.

<a id="lesson-1-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 1.3.3 / Steps 4–5 · Work it out · Count events and positive outcomes within one group of a table</strong></p>

<a id="lesson-1-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The first four records are two phone calls followed by two email calls. In each channel the outcomes add to one. The channel totals are two calls each, even though several entries describe the same customer. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For two illustrative email outcomes 1 and 0, what would a grouped summary report?

**Worked reasoning.** Count both events, sum the outcomes to one, and divide one by two.

Write two tally lines by hand, one per channel. Add one event tick for every row and a positive tick only for outcome 1. The program inserts the four typed records into an in-memory SQLite table and groups by channel. The output is (email, 2, 1) and (phone, 2, 1).

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.3.3**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE calls (channel TEXT, outcome INTEGER)")
        db.executemany("INSERT INTO calls VALUES (?, ?)", zip(channels, targets))
        grouped = db.execute("SELECT channel, COUNT(*), SUM(outcome) FROM calls GROUP BY channel ORDER BY channel")
        print("1.3.3 channel, events and positives:", grouped.fetchall())

### Miniature worked example and further practice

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

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 5 · <code>rows</code> | <code>[[&#x27;A&#x27;, 5], [&#x27;B&#x27;, 4]]</code> |
| Terminal · final line | <code>[(&#x27;A&#x27;, 5), (&#x27;B&#x27;, 4)]</code> |

</details>

<a id="lesson-1-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 1.3.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

Use channel tallies to check which records enter an evaluation slice. The all-data aggregate cannot set training parameters. A model fitted on training calls still scores each new record separately; the SQL table summarizes evidence about those records. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

The backend accepts one count and channel. Submitting the report’s two email calls as `prior_contacts=2` would mistake an event total for a person’s history. The correct request for either observed email row uses 1 and yields 33.0%. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Write two tally lines by hand, one per channel.

**Check your understanding.** Why do COUNT and SUM give different answers in each group?

**Try it.** For the two email rows calculate event count, positive count and positive fraction.

[Check the shared-project answers](../shared-project-answers.md#answer-1-3-3)

<a id="quiz-1-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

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

**You’re ready to continue when you can count events and positive outcomes within one group of a table** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.3.4 · Compute Environments](04-compute-environments.md#estimate-a-computation-before-choosing-hardware). There you will estimate the storage for a numerical input and state what that estimate leaves out.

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
