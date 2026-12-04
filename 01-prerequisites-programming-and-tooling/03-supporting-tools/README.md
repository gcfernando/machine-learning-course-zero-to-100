<!-- node-id: 1.3; role: topic -->
# Move a record between representations

**By the end of this unit, you can turn a raw row into a request that can be exchanged between programs.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → 1.3 Supporting Tools

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.3 · Supporting Tools.

1. **1.3.1** [Development Environment](01-development-environment.md)
2. **1.3.2** [Version Control and Collaboration](02-version-control.md)
3. **1.3.3** [Data Access](03-data-access.md)
4. **1.3.4** [Compute Environments](04-compute-environments.md)
5. **1.3.5** [Read, Exchange and Serialize Data](05-read-exchange-and-serialize.md)

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1 · Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) introduces how to separate the work Python does during training from the work it repeats for one incoming call.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Move a record between representations](#lesson-1-3-part-1) · [2. Work it out · Turn a raw row into a request that can be exchanged between programs](#lesson-1-3-part-2) · [3. From the saved model to the browser](#lesson-1-3-part-3) · [Practice and answers](#lesson-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-1-3-part-1"></a>

<p class="lesson-band"><strong>Topic 1.3 / Steps 1–3 · Move a record between representations</strong></p>

<a id="lesson-1-3-step-1"></a>

## 1. Introduction: build intuition

You write a count on paper, another person types it into a form, and a program reads the saved message. How do you know the meaning survived the trip? You’ll round-trip a real row through the format the browser uses.

<a id="lesson-1-3-step-2"></a>

## 2. What it is and why it matters

A data boundary is a handoff between representations or programs. Serialization writes a value as text or bytes; deserialization reads it back. JSON can represent an integer, text or a missing value under a named key.

<a id="lesson-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

Use JSON to exchange small named records between the browser and the server. Use CSV for a flat table when everyone agrees how blanks and column types are interpreted. A text file by itself cannot enforce that agreement.

<a id="lesson-1-3-part-2"></a>

<p class="lesson-band"><strong>Topic 1.3 / Steps 4–5 · Work it out · Turn a raw row into a request that can be exchanged between programs</strong></p>

<a id="lesson-1-3-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

A CSV blank, the JSON literal null and Python’s None are different spellings of the same missing count. The string “null” would instead be four ordinary text characters. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** How should a blank travel between programs?

**Worked reasoning.** The request carries null. The text “null” would be a word rather than a missing value.

Take the first row and build the three-field request. `json.dumps` writes the message as JSON and `json.loads` reads it into Python again. Compare every field before and after the round trip. The count must come back as None, not as the text “None”.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.3**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    message = json.dumps(inputs(rows[0]))
    restored = json.loads(message)
    assert restored == inputs(rows[0])
    print("1.3 restored message:", restored)

### Miniature worked example and further practice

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

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>record</code> | <code>{&#x27;van&#x27;: &#x27;A&#x27;, &#x27;parcels&#x27;: 2}</code> |
| Line 3 · <code>text</code> | <code>&#x27;{&quot;parcels&quot;: 2, &quot;van&quot;: &quot;A&quot;}&#x27;</code> |
| Line 4 · <code>loaded</code> | <code>{&#x27;parcels&#x27;: 2, &#x27;van&#x27;: &#x27;A&#x27;}</code> |
| Terminal · final line | <code>2</code> |

</details>

<a id="lesson-1-3-part-3"></a>

<p class="lesson-band"><strong>Topic 1.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

The saved model also crosses a boundary. Its JSON holds learned numbers and category names together. A verified model digest and a checked request schema protect different parts of the handoff. The score uses the fitted training median after decoding. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

The client calls `JSON.stringify` on the form values. FastAPI reads the JSON object before the scorer checks the fields. A malformed message fails before a prediction can appear; a valid blank/phone message displays 29.5%. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Take the first row and build the three-field request.

**Check your understanding.** Which field needs a missing-value convention here?

**Try it.** Write the three-field JSON message for the blank first row and identify a similar-looking invalid representation.

[Check the shared-project answers](../shared-project-answers.md#answer-1-3)

<a id="quiz-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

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

**You’re ready to continue when you can turn a raw row into a request that can be exchanged between programs** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.3.1 · Development Environment](01-development-environment.md#record-the-environment-that-runs-your-code). There you will record the interpreter, folder and command needed to reproduce a Python run.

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
