<!-- node-id: 1.3.5; role: section -->
# Check a CSV and JSON round trip
<!-- learning-navigation: start 1.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 17 of 17 in this chapter**
> 📍 Course step 25 of 579 · Current lesson 1.3.5
>
> **[Next → 2 Mathematical foundations](../../02-mathematical-foundations/README.md#mathematical-foundations)**
>
> [← Previous · 1.3.4 Estimate a computation before choosing hardware](04-compute-environments.md#estimate-a-computation-before-choosing-hardware)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-3-5)

<!-- learning-navigation: end 1.3.5 top -->

[Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

Can a record travel through a file and a mock API without changing its ID? You need the preceding JSON example and file paths. A schema is an agreement about field names and types. Here id is text and parcels is a nonnegative whole count. ID 001 must keep both leading zeroes.

The input contains two rows, 001 with two parcels and 002 with five. A CSV stores fields as text. Convert only the count field to a number when loading. A mock API is a local function that accepts JSON text and returns JSON text, so this exercise requires no network service.

![CSV rows = 001,2 and 002,5; Load id as text and parcels as integer; JSON mock returns the same two records; Verified IDs = 001, 002; total = 7 parcels.](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1-3-5.png)

Read the boxes from top to bottom. Verified IDs = 001, 002; total = 7 parcels is the result to check. The labels above preserve the input names and units.

## Run and inspect

Use the course folder as your working directory. Save or open [examples/1-3-5.py](examples/1-3-5.py). Run `python 01-prerequisites-programming-and-tooling/03-supporting-tools/examples/1-3-5.py`.

```python
import csv
import json
from pathlib import Path
import tempfile
def mock_api(text):
    rows = json.loads(text)
    if not isinstance(rows, list):
        raise ValueError("JSON root must be a list")
    seen = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("every row must be an object")
        if set(row) != {"id", "parcels"} or not isinstance(row["id"], str) or not row["id"]:
            raise ValueError("invalid row schema")
        if type(row["parcels"]) is not int or row["parcels"] < 0:
            raise ValueError("count must be a nonnegative integer")
        if row["id"] in seen:
            raise ValueError("duplicate ID")
        seen.add(row["id"])
    return json.dumps(rows)
original = [{"id": "001", "parcels": 2}, {"id": "002", "parcels": 5}]
with tempfile.TemporaryDirectory() as work:
    path = Path(work) / "orders.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["id", "parcels"])
        writer.writeheader()
        writer.writerows(original)
    with path.open(newline="", encoding="utf-8") as stream:
        loaded = [{"id": row["id"], "parcels": int(row["parcels"])} for row in csv.DictReader(stream)]
    returned = json.loads(mock_api(json.dumps(loaded)))
assert returned == original
print([row["id"] for row in returned])
print(sum(row["parcels"] for row in returned))
```

The expected terminal output is

```text
['001', '002']
7
```

The mock validates fields before returning data. The word def defines the function. with closes each file when its block ends. newline preserves CSV handling and encoding makes text interpretation explicit. DictReader maps headings to text fields. int converts only parcels. The list comprehension repeats that conversion for each row. assert stops if the loaded records differ. The output shows preserved IDs and the seven-parcel total. Try changing the second count to 6 to get eight. A ValueError from int means a count is malformed. Correct or review the source before retrying. Do not convert an identifier to int because leading zeros would be lost.

## Diagnose a serialization boundary

Serialization turns in-memory values into a transport representation, such as JSON text. A receiver must validate that representation before trusting its fields. A numeric-looking string "2" has a different type from the number 2. A boolean also needs an explicit rule because Python treats bool as related to int. The fixture accepts only actual nonnegative integers for parcel counts.

Run `python -c "import sys; print(sys.executable)"` from the same terminal when a dependency fails to import. Install packages through that interpreter's `-m pip`. Inspect the requested file path relative to the working folder, and read text using the declared UTF-8 encoding. A JSON parse error occurs before row validation and should identify the exchange step. Unknown fields, duplicate identifiers and missing fields can change the meaning of the records even when JSON parsing succeeds.

The existing mock in this lesson accepts a JSON array with id and parcels fields. In a real receiver first check that the root is a list and each row is a dictionary, then apply those field checks and reject repeated IDs. Keep leading zeros in identifiers by preserving their text type. Parameterize SQL values as shown in the data-access lesson so values enter as data.

<a id="quiz-1-3-5"></a>

## Practical quiz

> [!TIP]
> Round-trip IDs 010 and 011 with counts 3 and 8. Report returned IDs and total. Send a row with parcels set to -1 to mock_api and explain the response.

Attempt it before opening the answer. Produce the requested values and explain their meaning.

<details><summary><strong>Optional hint</strong></summary>

Change the original records, then use json.dumps to supply a deliberately bad row to the mock.

</details>

[Worked answer](solutions/1-3-5.md) · [Fresh retry](practice/1-3-5.md)

You are ready when your values agree with the answer and you can explain each unit or status. If a step needed help, revisit this worked example and try the fresh retry before opening its answer.

[Sources and verified scope](../../docs/chapter-one-tools-sources.md)


[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 17 of 17 in this chapter**
> 📍 Course step 25 of 579 · Current lesson 1.3.5
>
> **[Next → 2 Mathematical foundations](../../02-mathematical-foundations/README.md#mathematical-foundations)**
>
> [← Previous · 1.3.4 Estimate a computation before choosing hardware](04-compute-environments.md#estimate-a-computation-before-choosing-hardware)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-3-5)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/03-supporting-tools/figures/1-3-5.png)

<!-- learning-navigation: end 1.3.5 bottom -->
