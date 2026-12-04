<!-- node-id: 1.1.3; role: section -->
# Trace, debug and test a Python program

**By the end of this unit, you can design one passing and one failing test for a call input.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.1 Python for Machine Learning](README.md#python-for-machine-learning) → 1.1.3 Trace, Debug and Test a Python Program

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.1.3 · Trace, Debug and Test a Python Program.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.1 · Python for Machine Learning](README.md#python-for-machine-learning) introduces how to trace a running total through a list of call outcomes.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Trace, debug and test a Python program](#lesson-1-1-3-part-1) · [2. Work it out · Design one passing and one failing test for a call input](#lesson-1-1-3-part-2) · [3. From the saved model to the browser](#lesson-1-1-3-part-3) · [Practice and answers](#lesson-1-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 1.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 5 of 17 in this chapter**
> 📍 Course step 13 of 579 · Current lesson 1.1.3
>
> **[Next → 1.2 Trace values through a column calculation](../02-core-scientific-libraries/README.md#choose-a-tool-for-a-small-table)**
>
> [← Previous · 1.1.2 Make repeated numerical work measurable](02-efficient-numerical-code.md#make-repeated-numerical-work-measurable)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-1-3)

<!-- learning-navigation: end 1.1.3 top -->

</details>

<a id="lesson-1-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 1.1.3 / Steps 1–3 · Trace, debug and test a Python program</strong></p>

<a id="lesson-1-1-3-step-1"></a>

## 1. Introduction: build intuition

An empty cell reaches `int` and the program stops. That failure has already narrowed the search: something tried to read missing text as a number. You’ll locate that first wrong assumption and check its repair.

<a id="lesson-1-1-3-step-2"></a>

## 2. What it is and why it matters

Debugging means finding why observed behavior differs from expected behavior. A traceback identifies the failing operation. A regression test runs a specific case again to detect the same mistake later.

<a id="lesson-1-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

Use a tiny input that still triggers the error. A blank is useful for testing the missing-count path. A negative count tests an entirely different rule. Hiding every exception would make both cases look like ordinary missing data.

<a id="lesson-1-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 1.1.3 / Steps 4–5 · Work it out · Design one passing and one failing test for a call input</strong></p>

<a id="lesson-1-1-3-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

On the first row the blank is valid under the data contract. The third row contains a normal count. Correct handling must accommodate both without replacing legitimate counts. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Which of 2 and −2 is a possible count of earlier contacts?

**Worked reasoning.** Two passes the count rule. A negative count should give a clear input error before scoring.

Predict the failing call: converting empty text with `int` raises `ValueError`. In programming.py the deliberate test catches that specific exception and checks the named `inputs` conversion instead. The expected before/after pair is empty text → `None`. The known text '1' becomes 1.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.1.3**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    try:
        int(rows[0]["prior_contacts"])
    except ValueError:
        print("1.1.3 blank count recovered as:", inputs(rows[0])["prior_contacts"])

### Miniature worked example and further practice

How do you find the first wrong step when a file calculation stops? Complete [language fundamentals](01-language-fundamentals.md) first. A traceback lists the calls and lines that led to a failure. Its last line names the exception and explains what went wrong. A minimal reproduction keeps the smallest input and code that still produce the problem. A test preserves a checked example so the same defect can be detected later.

Read [counts.txt](data/counts.txt). Its lines contain 2, 4 and 6 parcels. The file reader sees characters such as `"4"`. Converting them with `int` gives the number 4. Adding one to that number gives 5. The supplied sum job adds the three original counts to get 12.

![Raw text 4 converts to the integer 4 before adding one to produce 5.](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/trace.png)

Start with the first bar's label. It describes text that looks like a number. The middle bar is the converted number. The final bar shows the result of arithmetic after conversion. Equal-looking text and numbers support different operations.

This [small reproduction](examples/bad_type.py) deliberately fails.

```python
text = "4"
print(text + 1)
```

Run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/bad_type.py`. Python ends its traceback with `TypeError` explaining that it cannot concatenate a string and an integer. The path and line numbers depend on where you extracted the course. Read the indicated `text + 1` line. Convert a validated count with `int(text)` before adding. The recovered calculation `int("4") + 1` gives 5.

## Validate one field and reuse the reader

The local [parcel_tools.py](examples/parcel_tools.py) module names this conversion and checks its input.

```python
def parse_count(text: str) -> int:
    """Convert one nonnegative whole count or explain its failure."""
    stripped = text.strip()
    if not stripped.isascii() or not stripped.isdigit():
        raise ValueError("Count must contain digits 0 through 9")
    return int(stripped)
```

`strip` removes surrounding whitespace. `isascii` restricts characters to the ASCII range and `isdigit` asks whether every remaining character is a digit. Together they accept digits 0 through 9 and reject signs, decimals and words. `not` reverses each answer. `or` enters the branch if either check fails. `raise` stops the conversion with a named ValueError. The triple-quoted text describes the function. Zero is a valid count. A blank is rejected under this file's contract. This lesson's file contains required counts, so it uses a different missing-value policy from the later cleaning contract.

The matching [transform script](examples/transform.py) imports the function from the neighboring module, opens the file and reports the total. The default path is found from the script's location so it continues working after extraction.

```python
import argparse
import logging
from pathlib import Path
from parcel_tools import parse_count

def read_counts(path):
    counts = []
    with open(path, encoding="utf-8") as stream:
        for line in stream:
            counts.append(parse_count(line))
    return counts

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", default=str(Path(__file__).parent.parent / "data/counts.txt"))
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    counts = read_counts(args.input)
    logging.info("accepted %s counts", len(counts))
    print("total parcels", sum(counts))

if __name__ == "__main__":
    main()
```

`with` closes the stream after its block, including when a conversion raises an exception. An `import` makes another module's names available. `Path` represents a file path, and `/` joins a directory with a child path here. `__file__` holds the script filename. `parent` moves to its containing folder. `argparse` reads terminal arguments. `nargs="?"` makes this input path optional. The `if` guard runs main when this file is executed directly and lets tests import definitions without starting the command. `sum` adds all counts. Logging reports a run event, and `len` supplies its count of accepted rows. The `%s` placeholder is replaced by that count. `INFO` is the event level. Logs go to the error stream and printed results go to the ordinary output stream, so their order can vary in a merged terminal display.

Run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/transform.py` from the course folder. The output stream shows `total parcels 12` and the log stream shows `INFO accepted 3 counts`. Every record counted once, and two plus four plus six equals twelve.

Try these recoveries from the same folder. First provide `not-present.txt` after the script path. It raises FileNotFoundError. Restore the documented default by removing that extra argument and rerun. Next supply `01-prerequisites-programming-and-tooling/01-python-for-machine-learning/data/bad-counts.txt`. The row containing many raises ValueError. Inspect the raw row and restore a valid source value before converting it. Preserve that raw record when doing a real data job. Run the separate [bad_import.py](examples/bad_import.py) to see ModuleNotFoundError for the misspelled module. Correct its import to `from parcel_tools import parse_count` in a personal copy. Python can find the neighboring helper when the script is launched as documented. A library installation into a different interpreter would need a separate environment check.

To keep a batch running while preserving a bad record for review, catch the specific error at the boundary that owns the decision. The [handling example](examples/handle_bad_count.py) uses the same parser.

```python
from parcel_tools import parse_count
try:
    count = parse_count("many")
except ValueError as error:
    print("review raw count", "many")
    print(str(error))
```

Run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/handle_bad_count.py`. It prints `review raw count many` and `Count must contain digits 0 through 9`. `try` starts work that can fail. The matching `except ValueError` branch handles this conversion failure and retains the raw text. `as error` names its error object and `str` obtains its text. A different exception continues to its caller. In a saved data pipeline the review row also needs an ID and a reason so it can be reconciled with accepted output.

## Pause where the value changes

Run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/debug_one.py`. Its [source](examples/debug_one.py) sets `text = "4"`, calls `breakpoint()`, converts the text and adds one. At the `(Pdb)` prompt type `p text` to display `'4'`, `n` to execute the conversion, `p count` to see `4`, and `c` to continue. The program prints 5. These commands were exercised in the build. `p` prints an expression, `n` moves over one line and `c` continues. Pressing Enter at a debugger prompt can repeat the last command, so type the intended command explicitly.

## Keep a targeted test

After installing pytest as described in the language lesson, run `python -m pytest 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/test_parcel_tools.py -q` from the course folder. The checked environment used pytest 8.3.4. The summary contains `2 passed`. Startup duration varies. The test file imports the actual parser and checks both normal and invalid inputs.

```python
import pytest
from parcel_tools import parse_count

def test_recorded_count_and_surrounding_spaces():
    assert parse_count(" 4 ") == 4
    assert parse_count("0") == 0

def test_invalid_text_and_negative_count():
    for text in ["many", "-1", "", "3.5"]:
        with pytest.raises(ValueError):
            parse_count(text)
```

`assert` requires the comparison to be true. `==` compares values. pytest discovers functions beginning with test_. `pytest.raises` requires the conversion in its block to raise that error. A failing assertion points to the exact expected behavior. If you accidentally allow negative counts, the invalid-input test should fail and prompt a correction to the parser.

For a rough resource estimate, let n mean the number of input rows. The reader visits all n rows and stores n converted counts, so work and storage grow with n for similarly sized fields. This is called linear time and linear storage, written O(n). A list search by ID may inspect n rows. A dictionary built from unique IDs provides average constant-time lookup under ordinary hashing assumptions, written O(1), after spending O(n) to build the map. It also stores keys, values and table overhead. A dictionary keyed by a repeated ID would overwrite an earlier value, so preserve identity and duplicate policy before building it. String length and integer size also affect actual work and memory. Measure the actual program before selecting a more complicated design.

**Debugging.** Reproduce a failure on one small input. Print the input type and value before the failing line, explain the mismatch, then rerun the original failing case and a nearby valid case.

**Testing.** A regression test encodes the behavior you want to keep. After fixing a missing count that lost a valid zero, test both a blank value and zero so the original fault cannot silently return.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>text</code> | <code>&#x27;4&#x27;</code> |
| Error and recovery | <code>TypeError before repair. After repair: total parcels 12</code> |

</details>

<a id="lesson-1-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 1.1.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

Put this check before the model. The real cleaner also rejects negative counts. The model learns its median from accepted training rows only. Swallowing a bad value and pretending it was missing could admit records the cleaning contract was meant to exclude. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Blank/phone succeeds with a 29.5% display. A direct −3/phone probe returns HTTP 400. Comparing these cases distinguishes a parsing bug from proper validation. The browser shows an error when the request fails. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Predict the failing call: converting empty text with `int` raises `ValueError`.

**Check your understanding.** Why would catching every error and substituting zero be a poor repair?

**Try it.** Give one accepted input and one rejected input that should be in a regression test for the count field.

[Check the shared-project answers](../shared-project-answers.md#answer-1-1-3)

<a id="quiz-1-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use the fresh [quiz file](data/quiz-counts.txt) with counts 3, 5 and 7. Predict the total, then pass its repository-relative path to transform.py and run it. Report both the total and the accepted-count log. Create a personal one-row file containing three, run the same command with that file and identify the final exception and the failed conversion. Explain why changing this word to 0 without checking its source would change the data. Use the debugger example with text set to "5" and predict its final result before stepping. Run the targeted tests and explain one invalid-input case. Attempt these steps before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The input path follows the script path. Read the last traceback line, then the parser call immediately above it.

</details>

[Worked answer](solutions/1.1.3.md) · [Fresh retry](practice/1.1.3.md)

**Ready?** Continue when the normal run matches your total, you can explain the rejected row, and you can recover by supplying a verified valid input. If you need help, revisit the smallest failing example and attempt the fresh retry. Record the defect and its smallest reproducing input in your study log.

[Topic](README.md) · [Chapter](../README.md) · [Home](../../README.md) · [Sources](sources.md)

[Chapter completion sources](../completion-sources.md)

**You’re ready to continue when you can design one passing and one failing test for a call input** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.2 · Core Scientific Libraries](../02-core-scientific-libraries/README.md#choose-a-tool-for-a-small-table). There you will choose a Python library for reading a table, calculating a number or drawing a figure.

<!-- learning-navigation: start 1.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 5 of 17 in this chapter**
> 📍 Course step 13 of 579 · Current lesson 1.1.3
>
> **[Next → 1.2 Trace values through a column calculation](../02-core-scientific-libraries/README.md#choose-a-tool-for-a-small-table)**
>
> [← Previous · 1.1.2 Make repeated numerical work measurable](02-efficient-numerical-code.md#make-repeated-numerical-work-measurable)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-1-3)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/trace.png)

<!-- learning-navigation: end 1.1.3 bottom -->
