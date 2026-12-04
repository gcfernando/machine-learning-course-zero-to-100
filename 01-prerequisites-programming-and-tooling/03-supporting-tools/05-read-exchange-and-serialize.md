<!-- node-id: 1.3.5; role: section -->
# Check a CSV and JSON round trip

**By the end of this unit, you can serialize one valid request and identify an extra field that the service should reject.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.3 Supporting Tools](README.md#move-a-record-between-representations) → 1.3.5 Read, Exchange and Serialize Data

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.3.5 · Read, Exchange and Serialize Data.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.3 · Supporting Tools](README.md#move-a-record-between-representations) introduces how to turn a raw row into a request that can be exchanged between programs.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Check a CSV and JSON round trip](#lesson-1-3-5-part-1) · [2. Work it out · Serialize one valid request and identify an extra field that the service should reject](#lesson-1-3-5-part-2) · [3. From the saved model to the browser](#lesson-1-3-5-part-3) · [Practice and answers](#lesson-1-3-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-1-3-5-part-1"></a>

<p class="lesson-band"><strong>Section 1.3.5 / Steps 1–3 · Check a CSV and JSON round trip</strong></p>

<a id="lesson-1-3-5-step-1"></a>

## 1. Introduction: build intuition

A CSV import can look correct while quietly turning a missing count into a word. You’ll send a row through both formats and check that it still means the same thing when scored.

<a id="lesson-1-3-5-step-2"></a>

## 2. What it is and why it matters

A data contract names the accepted fields, types and units. A round-trip test encodes a known record, decodes it and compares what the consumer can do with the result. For prediction, structural equality and prediction equality answer complementary questions.

<a id="lesson-1-3-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

Use this check when one program writes data for another. Preserve identifiers in the source and audit trail. Include only permitted inputs in the prediction contract. Converting every string that looks numeric can corrupt identifiers and field semantics.

<a id="lesson-1-3-5-part-2"></a>

<p class="lesson-band"><strong>Section 1.3.5 / Steps 4–5 · Work it out · Serialize one valid request and identify an extra field that the service should reject</strong></p>

<a id="lesson-1-3-5-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The first row has the text ID call-0-00-0, a blank count, channel phone and a later target of 1. Sending the entire raw row would add future information and extra fields to the request. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-3-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Would adding the eventual outcome help reproduce a real pre-call request?

**Worked reasoning.** That outcome is unknown at decision time and is outside the request contract.

Read the CSV by header, map the blank to None, and create the named request. Encode it as JSON and decode it again. The final project check sends that decoded value to the frozen predictor, which returns about 0.294899. A test probe replacing null with the string “null” should fail.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.3.5**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    with (ROOT / "data/raw.csv").open(newline="", encoding="utf-8") as source:
        first_message = json.loads(json.dumps(inputs(next(csv.DictReader(source)))))
    print("1.3.5 score after CSV-to-JSON exchange:", predict(model, first_message)["probability_subscribed"])

### Miniature worked example and further practice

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

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.3.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 21 · <code>original</code> | <code>[{&#x27;id&#x27;: &#x27;001&#x27;, &#x27;parcels&#x27;: 2}, {&#x27;id&#x27;: &#x27;002&#x27;, &#x27;parcels&#x27;: 5}]</code> |
| Terminal · final line | <code>7</code> |

</details>

<a id="lesson-1-3-5-part-3"></a>

<p class="lesson-band"><strong>Section 1.3.5 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-3-5-step-6"></a>

## 6. Show how to apply the concept to a model

Feature extraction and serialization end before model scoring. The runtime validates the contract, restores the training replacement and keeps the fitted feature order. It loads the saved policy rather than making a new threshold choice from a request. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-3-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Trace the first row through the shared sequence diagram. The browser sends `prior_contacts:null`, the backend applies 3, and the response supplies the probability and model version for the display. The client handles an invalid response or connection failure without displaying an old estimate. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-3-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Read the CSV by header, map the blank to None, and create the named request.

**Check your understanding.** Why check the score after the structural round trip?

**Try it.** Construct a valid request from the third row and one invalid variant with a leaked target field. Predict the two outcomes of validation.

[Check the shared-project answers](../shared-project-answers.md#answer-1-3-5)

<a id="quiz-1-3-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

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

**You’re ready to continue when you can serialize one valid request and identify an extra field that the service should reject** on the closing exercise and explain how you checked your answer.

**Next unit.** [2 · Mathematical Foundations](../../02-mathematical-foundations/README.md#mathematical-foundations). There you will use a small table of outcomes to calculate the squared error of a probability guess.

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
